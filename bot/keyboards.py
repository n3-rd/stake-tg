"""Inline and reply keyboards."""

from __future__ import annotations

from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)

from bot.storage import AWAITING_LINK

CLAIM_TEXT = "💰 Claim Bonus"

CB_CLAIM = "bonus:claim"
CB_STATUS = "bonus:status"
CB_LINKED = "bonus:linked"


def main_reply_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=CLAIM_TEXT)]],
        resize_keyboard=True,
        is_persistent=True,
        input_field_placeholder="Tap Claim Bonus",
    )


def start_keyboard(status: str | None) -> InlineKeyboardMarkup:
    """Claim button for new users, status button for returning ones."""
    if status is None:
        button = InlineKeyboardButton(text="💎 Claim Bonus", callback_data=CB_CLAIM)
    else:
        button = InlineKeyboardButton(text="📊 Bonus Status", callback_data=CB_STATUS)
    return InlineKeyboardMarkup(inline_keyboard=[[button]])


def link_keyboard(stake_url: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="🔗 Link Account", url=stake_url)]]
    )


def status_keyboard(stake_url: str, status: str | None) -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(text="🔗 Complete Linking", url=stake_url)],
    ]
    if status == AWAITING_LINK:
        rows.append(
            [InlineKeyboardButton(text="✅ I've Linked My Account", callback_data=CB_LINKED)]
        )
    return InlineKeyboardMarkup(inline_keyboard=rows)


def open_stake_keyboard(stake_url: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="🔗 Open Stake", url=stake_url)]]
    )
