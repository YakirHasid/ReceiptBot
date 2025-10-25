import logging
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from constants import TOKEN
from commands import start_command, help_command
from handlers import handle_photo, handle_message, error

# ReceiptBot logger
from logger import logger, save_message_to_log

if __name__ == '__main__':
    logger.info('Starting Receipt Bot...')
    # also write a structured system log entry
    save_message_to_log(direction='SYSTEM', message='Starting Receipt Bot...')

    app = Application.builder().token(TOKEN).read_timeout(30).write_timeout(30).build()

    # Commands
    app.add_handler(CommandHandler('start', start_command))
    app.add_handler(CommandHandler('help', help_command))
    
    # Photo Handler - This will handle receipt images
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

    # Messages
    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    # Errors
    app.add_error_handler(error)

    # Polls the bot
    logger.info('Polling...')
    save_message_to_log(direction='SYSTEM', message='Polling...')
    app.run_polling(poll_interval=3)