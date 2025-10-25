import os
from dotenv import load_dotenv
import pytz

# Load environment variables
load_dotenv()

# Bot Token
TOKEN = os.getenv('BOT_TOKEN')

# Database Connection
DATABASE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'receipts.db')
CONNECTION_STRING = f'file:{DATABASE_PATH}?mode=rw'

# Timezone
SERVER_TZ = pytz.timezone('Asia/Jerusalem')

# File Status Constants
FILE_STATUS_PENDING = 0
FILE_STATUS_PROCESSED = 1
FILE_STATUS_ERROR = 2