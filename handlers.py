from telegram import Update
from telegram.ext import ContextTypes
from database import save_receipt_to_db
import pytesseract
from PIL import Image
import io
import aiohttp

# logging
from logger import logger, save_message_to_log

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle receipt photos sent by users"""
    try:
        logger.info(f'Received photo from user {update.message.from_user.id}')
        # Get the photo with highest resolution
        photo = update.message.photo[-1]
        
        # Get the file from Telegram
        file = await context.bot.get_file(photo.file_id)
        
        # Download the image
        async with aiohttp.ClientSession() as session:
            async with session.get(file.file_path) as response:
                if response.status == 200:
                    image_data = await response.read()
                    
                    # Convert to PIL Image
                    image = Image.open(io.BytesIO(image_data))
                    
                    # Extract text using OCR
                    text_content = pytesseract.image_to_string(image)
                    logger.info(f'OCR extracted {len(text_content)} characters for file {photo.file_id}')
                    
                    # Save to database
                    file_info = {
                        'file_id': photo.file_id,
                        'file_unique_id': photo.file_unique_id,
                        'width': photo.width,
                        'height': photo.height
                    }
                    
                    success = save_receipt_to_db(file_info, text_content, update, context)
                    if success:
                        logger.info(f'Receipt saved for user {update.message.from_user.id} file {photo.file_id}')
                        save_message_to_log(update, context, direction='BOT->USER', message='Receipt saved and processed')
                        await update.message.reply_text("✅ Receipt saved and processed successfully!")
                    else:
                        logger.error(f'Failed saving receipt for user {update.message.from_user.id} file {photo.file_id}')
                        save_message_to_log(update, context, direction='BOT->USER', message='Error saving receipt')
                        await update.message.reply_text("❌ Error saving receipt. Please try again.")
                else:
                    logger.error(f'Failed to download image for file {photo.file_id}, status {response.status}')
                    save_message_to_log(update, context, direction='BOT->USER', message='Error downloading image')
                    await update.message.reply_text("❌ Error downloading image. Please try again.")
    except Exception as e:
        logger.exception(f"Error processing receipt: {e}")
        save_message_to_log(update, context, direction='SYSTEM', message=f'Error processing receipt: {e}')
        await update.message.reply_text("❌ Error processing receipt. Please try again.")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle text messages"""
    text = update.message.text
    logger.info(f'Received text message from {update.message.from_user.id}: {text}')
    save_message_to_log(update, context, direction='USER->BOT', message=text)
    await update.message.reply_text("Please send a photo of a receipt to process it.")

async def error(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle errors"""
    logger.exception(f'Update {update} caused error {context.error}')
    save_message_to_log(update, context, direction='SYSTEM', message=f'Error: {context.error}')