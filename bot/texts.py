"""All user-facing copy in one place, HTML parse mode."""

START_CAPTION = (
    "<b>What can this bot do?</b>\n"
    "VIP Rewards helps members access exclusive content, loyalty rewards, "
    "special offers, and community benefits through a simple Telegram experience.\n\n"
    "<i>Tap the button below to claim your bonus.</i>"
)

START_PROMPT = "👇 Use the <b>💰 Claim Bonus</b> button below to get started."

START_PROMPT_RETURNING = (
    "👇 Use the <b>💰 Claim Bonus</b> button below to see your bonus status."
)

# Sent as a photo caption together with the "Link Account" URL button.
LINK_TO_CLAIM = (
    "🔗 <b>Link your Stake account to claim your bonus</b>\n"
    "Tap <b>Link Account</b> below to continue."
)

WELCOME_BACK = (
    "👋 <b>Welcome back</b>\n\n"
    "You're one step away from your bonus.\n\n"
    "• Haven't linked yet? Tap <b>Complete Linking</b> to link your Stake account "
    "and claim your bonus.\n"
    "• Already linked? Tap <b>I've Linked My Account</b> and we'll start processing it."
)

PROCESSING = (
    "⏳ <b>Your bonus is being processed.</b>\n\n"
    "We'll notify you as soon as it's active. You can keep playing in the meantime."
)

NOT_CLAIMED = "You haven't started yet. Tap <b>💰 Claim Bonus</b> to get started."

# Callback alerts are plain text, not HTML.
ALERT_NOT_CLAIMED = "You haven't started yet. Tap Claim Bonus to get started."

ALREADY_PROCESSING = (
    "✅ Your bonus is already being processed — nothing else to do right now."
)

RESET_DONE = (
    "♻️ Demo state reset. Tap <b>💰 Claim Bonus</b> to run through the flow again."
)

RESET_NOTHING = "Nothing to reset — you haven't started yet."

NOT_AUTHORIZED = "⛔ You're not allowed to use that command."

# Temporary status messages, deleted after PROCESSING_DELAY seconds.
PROCESSING_CLAIM = "⏳ Processing your bonus…"
PROCESSING_LINK = "⏳ Verifying your account…"

YOUR_ID = (
    "Your Telegram user ID is <code>{user_id}</code>.\n"
    "Add it to <code>ADMIN_IDS</code> in .env to unlock /reset."
)

FALLBACK = (
    "I'm a demo bot, so buttons are how we get around 🙂\n"
    "Tap <b>💰 Claim Bonus</b> below to start."
)
