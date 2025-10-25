from telegram import Update
from telegram.ext import ContextTypes
import sqlite3
import os
from datetime import datetime
from constants import CONNECTION_STRING, SERVER_TZ, FILE_STATUS_PENDING, DATABASE_PATH
from logger import logger, save_message_to_log

def init_db():
    """Initialize the database with schema if it doesn't exist"""
    if not os.path.exists(DATABASE_PATH):
        conn = sqlite3.connect(DATABASE_PATH)
        with conn:
            with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src', 'ReceiptBot_SQLite.sql')) as f:
                conn.executescript(f.read())

def save_receipt_to_db(file_info, text_content, update: Update, context: ContextTypes.DEFAULT_TYPE):
    init_db()
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        with conn:
            cursor = conn.cursor()
            
            # Save user information
            user = {
                'userId': update.message.from_user.id,
                'firstName': update.message.chat.first_name,
                'surName': update.message.chat.last_name,
                'username': update.message.chat.username
            }

            # Check if user exists
            isUserExists = cursor.execute('SELECT userId FROM Users WHERE userId=?', (user['userId'],)).fetchone() is not None

            # Add new user if not exists
            if not isUserExists:
                logger.info(f'New User discovered, entering into database: {user["userId"]}')
                save_message_to_log(update, context, direction='SYSTEM', message=f'New user: {user["userId"]}')
                cursor.execute('Insert INTO Users (userId, firstName, surName, username)'
                            f'VALUES (?, ?, ?, ?)',
                            (user['userId'], user['firstName'], user['surName'], user['username']))

            # Save receipt information
            cursor.execute('Insert INTO Receipts (fileId, userId, timestamp, status, content)'
                        f'VALUES (?, ?, ?, ?, ?)',
                        (file_info['file_id'], user['userId'], 
                         datetime.now().astimezone(tz=SERVER_TZ).strftime('%Y-%m-%d %H:%M:%S'),
                         FILE_STATUS_PENDING, text_content))

            return True
    except Exception as e:
        logger.exception(f'Exception with connection to Database: {e}')
        save_message_to_log(update, context, direction='SYSTEM', message=f'Database exception: {e}')
        return False

def get_user_receipts(user_id: int):
    init_db()
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        with conn:
            cursor = conn.cursor()
            receipts = cursor.execute('''
                SELECT r.fileId, r.timestamp, r.status, r.content
                FROM Receipts r
                WHERE r.userId = ?
                ORDER BY r.timestamp DESC
            ''', (user_id,)).fetchall()
            return receipts
    except Exception as e:
        print(f'Exception with connection to Database: {e}')
        return []