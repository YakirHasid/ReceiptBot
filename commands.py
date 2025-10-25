from telegram import Update
from telegram.ext import ContextTypes

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a message when the command /start is issued."""
    welcome_message = (
        "👋 Welcome to ReceiptBot!\n\n"
        "I can help you process and store your receipts.\n"
        "Simply send me a photo of any receipt, and I'll:\n"
        "📸 Store the image\n"
        "📝 Extract the text\n"
        "💾 Save all information to the database\n\n"
        "Use /help to see all available commands."
    )
    await update.message.reply_text(welcome_message)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a message when the command /help is issued."""
    help_message = (
        "🤖 ReceiptBot Commands:\n\n"
        "/start - Start the bot\n"
        "/help - Show this help message\n\n"
        "Simply send a photo of a receipt to process it!"
    )
    await update.message.reply_text(help_message)