"""Handlers for the demo flow: start -> claim -> link -> processing."""

from __future__ import annotations

import asyncio
import logging

from aiogram import F, Router
from aiogram.enums import ChatAction
from aiogram.exceptions import TelegramAPIError, TelegramBadRequest
from aiogram.filters import Command, CommandStart
from aiogram.types import CallbackQuery, FSInputFile, Message

from bot import keyboards, texts
from bot.keyboards import CB_CLAIM, CB_LINKED, CB_STATUS, CLAIM_TEXT
from bot.settings import Settings
from bot.storage import AWAITING_LINK, PROCESSING, Storage

logger = logging.getLogger(__name__)

router = Router(name="bonus")


# --------------------------------------------------------------------------- #
# Sending helpers
# --------------------------------------------------------------------------- #

async def _show_processing(message: Message, settings: Settings, text: str) -> None:
    """Show a temporary status message, wait, then delete it.

    Keeps multi-step actions from feeling instant. PROCESSING_DELAY=0 disables it.
    """
    if settings.processing_delay <= 0:
        return
    logger.info("Showing processing notice in chat %s", message.chat.id)
    try:
        await message.bot.send_chat_action(
            chat_id=message.chat.id, action=ChatAction.TYPING
        )
        notice = await message.answer(text)
    except TelegramAPIError:
        logger.warning("Could not show processing notice", exc_info=True)
        return

    await asyncio.sleep(settings.processing_delay)
    try:
        await message.bot.delete_message(
            chat_id=notice.chat.id, message_id=notice.message_id
        )
    except TelegramAPIError:
        logger.debug("Could not delete processing notice", exc_info=True)


async def _send_banner(message: Message, settings: Settings, status: str | None) -> None:
    markup = keyboards.start_keyboard(status)
    if settings.banner_path.exists():
        await message.answer_photo(
            FSInputFile(settings.banner_path),
            caption=texts.START_CAPTION,
            reply_markup=markup,
        )
    else:
        logger.warning("Banner not found at %s, sending text instead", settings.banner_path)
        await message.answer(texts.START_CAPTION, reply_markup=markup)


async def _send_claim_result(message: Message, settings: Settings) -> None:
    """The 'link your account to claim' message with the redirect button."""
    markup = keyboards.link_keyboard(settings.stake_url)
    if settings.gift_path.exists():
        await message.answer_photo(
            FSInputFile(settings.gift_path),
            caption=texts.LINK_TO_CLAIM,
            reply_markup=markup,
        )
    else:
        await message.answer(texts.LINK_TO_CLAIM, reply_markup=markup)


async def _send_status(message: Message, settings: Settings, store: Storage) -> None:
    """Returning-user card: awaiting link, processing, or nothing claimed."""
    status = store.get_status(message.from_user.id)
    if status is None:
        await message.answer(
            texts.NOT_CLAIMED, reply_markup=keyboards.start_keyboard(None)
        )
    elif status == PROCESSING:
        await message.answer(
            texts.PROCESSING,
            reply_markup=keyboards.open_stake_keyboard(settings.stake_url),
        )
    else:
        await message.answer(
            texts.WELCOME_BACK,
            reply_markup=keyboards.status_keyboard(settings.stake_url, status),
        )


async def _claim_or_status(message: Message, settings: Settings, store: Storage) -> None:
    if store.claim(message.from_user.id, message.from_user.username):
        logger.info("Claim created for user %s", message.from_user.id)
        await _show_processing(message, settings, texts.PROCESSING_CLAIM)
        await _send_claim_result(message, settings)
    else:
        await _send_status(message, settings, store)


# --------------------------------------------------------------------------- #
# Commands
# --------------------------------------------------------------------------- #

@router.message(CommandStart())
async def cmd_start(message: Message, settings: Settings, store: Storage) -> None:
    status = store.get_status(message.from_user.id)
    await _send_banner(message, settings, status)
    prompt = texts.START_PROMPT if status is None else texts.START_PROMPT_RETURNING
    await message.answer(prompt, reply_markup=keyboards.main_reply_keyboard())


@router.message(Command("id"))
async def cmd_id(message: Message) -> None:
    await message.answer(
        texts.YOUR_ID.format(user_id=message.from_user.id),
        reply_markup=keyboards.main_reply_keyboard(),
    )


@router.message(Command("reset"))
async def cmd_reset(message: Message, settings: Settings, store: Storage) -> None:
    user_id = message.from_user.id
    if settings.admin_ids and user_id not in settings.admin_ids:
        await message.answer(texts.NOT_AUTHORIZED)
        return
    removed = store.reset(user_id)
    logger.info("Reset requested by %s (removed=%s)", user_id, removed)
    await message.answer(
        texts.RESET_DONE if removed else texts.RESET_NOTHING,
        reply_markup=keyboards.main_reply_keyboard(),
    )


# --------------------------------------------------------------------------- #
# Claim entry points
# --------------------------------------------------------------------------- #

@router.callback_query(F.data == CB_CLAIM)
async def on_claim_callback(
    callback: CallbackQuery, settings: Settings, store: Storage
) -> None:
    await callback.answer()
    if callback.message is None:
        # The original message is gone; answer with a fresh one.
        if callback.bot is not None:
            await callback.bot.send_message(callback.from_user.id, texts.FALLBACK)
        return

    if store.claim(callback.from_user.id, callback.from_user.username):
        logger.info("Claim created for user %s", callback.from_user.id)
        try:
            await callback.message.edit_reply_markup(reply_markup=None)
        except TelegramBadRequest:
            pass
        await _show_processing(callback.message, settings, texts.PROCESSING_CLAIM)
        await _send_claim_result(callback.message, settings)
    else:
        await _send_status(callback.message, settings, store)


@router.callback_query(F.data == CB_STATUS)
async def on_status_callback(
    callback: CallbackQuery, settings: Settings, store: Storage
) -> None:
    await callback.answer()
    if callback.message is not None:
        await _send_status(callback.message, settings, store)


@router.callback_query(F.data == CB_LINKED)
async def on_linked_callback(
    callback: CallbackQuery, settings: Settings, store: Storage
) -> None:
    status = store.get_status(callback.from_user.id)
    if status is None:
        await callback.answer(texts.ALERT_NOT_CLAIMED, show_alert=True)
        return
    if status == PROCESSING:
        await callback.answer(texts.ALREADY_PROCESSING, show_alert=True)
        return

    store.mark_linked(callback.from_user.id)
    logger.info("User %s marked as linked", callback.from_user.id)
    await callback.answer()
    if callback.message is None:
        return
    await _show_processing(callback.message, settings, texts.PROCESSING_LINK)
    try:
        await callback.message.edit_text(
            texts.PROCESSING,
            reply_markup=keyboards.open_stake_keyboard(settings.stake_url),
        )
    except TelegramBadRequest:
        await callback.message.answer(
            texts.PROCESSING,
            reply_markup=keyboards.open_stake_keyboard(settings.stake_url),
        )


@router.message(F.text == CLAIM_TEXT)
async def on_claim_text(message: Message, settings: Settings, store: Storage) -> None:
    await _claim_or_status(message, settings, store)


# --------------------------------------------------------------------------- #
# Fallback (private chats only, keeps group noise out)
# --------------------------------------------------------------------------- #

@router.message(F.text, F.chat.type == "private")
async def on_any_text(message: Message) -> None:
    await message.answer(texts.FALLBACK)
