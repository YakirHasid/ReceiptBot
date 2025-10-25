from datetime import datetime
import logging
import os
from logging.handlers import TimedRotatingFileHandler

from telegram import Update
from telegram.ext import ContextTypes

from constants import SERVER_TZ

# Ensure log folder exists
LOG_FOLDER = os.path.join('.', 'logs')
if not os.path.exists(LOG_FOLDER):
    os.makedirs(LOG_FOLDER, exist_ok=True)

LOG_FNAME = datetime.now().strftime('mylogfile_%Y_%m_%d_%H_%M.log')
LOG_PATH = os.path.join(LOG_FOLDER, LOG_FNAME)

# Create a logger
logger = logging.getLogger('ReceiptBot')
logger.setLevel(logging.INFO)

# File handler (timed rotating at midnight)
file_handler = TimedRotatingFileHandler(LOG_PATH, when='midnight', backupCount=7, encoding='utf-8')
file_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(file_formatter)
logger.addHandler(file_handler)

# Console handler
console_handler = logging.StreamHandler()
console_handler.setFormatter(file_formatter)
logger.addHandler(console_handler)

# Reduce noisy loggers
logging.getLogger('httpx').setLevel(logging.WARNING)


def save_message_to_log(update: Update = None, context: ContextTypes.DEFAULT_TYPE = None, *,
                        direction: str = 'USER->BOT', message: str = None, served: str = None):
    """Log a structured message. direction is one of: 'USER->BOT', 'BOT->USER', 'SYSTEM'.

    If `update` is provided, basic sender/receiver info and timestamp will be extracted.
    """
    try:
        sender = '(SYSTEM)'
        receiver = '(SYSTEM)'
        timestamp = datetime.now().astimezone(tz=SERVER_TZ).isoformat(sep=' ', timespec='seconds')

        if update is not None:
            try:
                sender = f'({update.message.from_user.username}) ({update.message.from_user.id}) ({getattr(update.message.from_user, "full_name", "")})'
            except Exception:
                sender = str(getattr(update, 'effective_user', '(unknown)'))

            if context is not None and hasattr(context, 'bot'):
                try:
                    receiver = f'({context.bot.username}) ({context.bot.id}) ({getattr(context.bot, "name", "")})'
                except Exception:
                    receiver = str(getattr(context.bot, 'id', '(bot)'))

            if getattr(update, 'message', None) and getattr(update.message, 'date', None):
                try:
                    timestamp = update.message.date.astimezone(tz=SERVER_TZ).isoformat(sep=' ', timespec='seconds')
                except Exception:
                    timestamp = datetime.now().astimezone(tz=SERVER_TZ).isoformat(sep=' ', timespec='seconds')

        # Build message content
        content = message if message is not None else ''
        if served is not None:
            content = f'served {served}'

        log_type = 'Info'
        if direction == 'BOT->USER':
            log_type = 'Bot Message'
        elif direction == 'USER->BOT':
            log_type = 'User Message'
        elif direction == 'SYSTEM':
            log_type = 'System'

        msg = f'[{log_type}] : FROM-[{sender}] TO-[{receiver}] CONTAINS-[{content}] TIMESTAMP-[{timestamp}]'
        logger.info(msg)
        return True
    except Exception as e:
        # Fallback to printing if logging fails
        print(f'Failed to log message: {e}')
        return False
