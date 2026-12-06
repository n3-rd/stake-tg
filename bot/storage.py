"""Tiny SQLite claim store.

The bot only needs to remember, per Telegram user, whether they have claimed
and whether they told us they linked their account. SQLite keeps that across
restarts and Coolify redeploys (as long as /app/data is a persistent volume).
"""

from __future__ import annotations

import sqlite3
import threading
from datetime import datetime, timezone
from pathlib import Path

AWAITING_LINK = "awaiting_link"
PROCESSING = "processing"


def _utcnow() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class Storage:
    def __init__(self, path: Path) -> None:
        self.path = path
        self._lock = threading.Lock()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.path, timeout=10)
        conn.row_factory = sqlite3.Row
        return conn

    def init(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self._lock:
            conn = self._connect()
            try:
                with conn:
                    conn.execute(
                        """
                        CREATE TABLE IF NOT EXISTS users (
                            tg_id       INTEGER PRIMARY KEY,
                            status      TEXT NOT NULL,
                            tg_username TEXT,
                            claimed_at  TEXT NOT NULL,
                            updated_at  TEXT NOT NULL
                        )
                        """
                    )
            finally:
                conn.close()

    def get_status(self, tg_id: int) -> str | None:
        with self._lock:
            conn = self._connect()
            try:
                row = conn.execute(
                    "SELECT status FROM users WHERE tg_id = ?", (tg_id,)
                ).fetchone()
                return row["status"] if row else None
            finally:
                conn.close()

    def claim(self, tg_id: int, tg_username: str | None) -> bool:
        """Record a claim. Returns False if the user had already claimed."""
        now = _utcnow()
        with self._lock:
            conn = self._connect()
            try:
                with conn:
                    cur = conn.execute(
                        """
                        INSERT OR IGNORE INTO users
                            (tg_id, status, tg_username, claimed_at, updated_at)
                        VALUES (?, ?, ?, ?, ?)
                        """,
                        (tg_id, AWAITING_LINK, tg_username, now, now),
                    )
                    return cur.rowcount == 1
            finally:
                conn.close()

    def mark_linked(self, tg_id: int) -> None:
        now = _utcnow()
        with self._lock:
            conn = self._connect()
            try:
                with conn:
                    conn.execute(
                        "UPDATE users SET status = ?, updated_at = ? WHERE tg_id = ?",
                        (PROCESSING, now, tg_id),
                    )
            finally:
                conn.close()

    def reset(self, tg_id: int) -> bool:
        """Delete a user's claim. Returns True if there was something to delete."""
        with self._lock:
            conn = self._connect()
            try:
                with conn:
                    cur = conn.execute("DELETE FROM users WHERE tg_id = ?", (tg_id,))
                    return cur.rowcount > 0
            finally:
                conn.close()
