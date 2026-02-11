import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

# --- Basic logging (helpful for Render logs) ---
logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("telegram-bot")

TOKEN = os.getenv("BOT_TOKEN")  # Set this in your hosting environment (Render/Railway/etc.)

# --- Handlers ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Replies when user sends /start."""
    await update.message.reply_text(
        "Hello! 👋\n\n"
        "✅ Online na ako.\n"
        "Mag-message ka lang at magre-reply ako (echo bot)."
    )

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Replies to normal text messages."""
    if not update.message or not update.message.text:
        return
    await update.message.reply_text(f"Natanggap ko: {update.message.text}")

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Logs errors."""
    logger.exception("Exception while handling an update:", exc_info=context.error)

def main() -> None:
    if not TOKEN:
        raise RuntimeError(
            "Missing BOT_TOKEN environment variable.\n"
            "Set it like:\n"
            "  export BOT_TOKEN='123456:ABC...'\n"
            "or add BOT_TOKEN in your host's Environment Variables."
        )

    app = Application.builder().token(TOKEN).build()

    # Commands
    app.add_handler(CommandHandler("start", start))

    # Messages (all text that is NOT a command)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # Errors
    app.add_error_handler(error_handler)

    logger.info("Bot is starting (polling)...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
