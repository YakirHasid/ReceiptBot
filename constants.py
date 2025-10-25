import os
from dotenv import load_dotenv
import pytz

# Load environment variables
load_dotenv()

# Bot Token
TOKEN = os.getenv('BOT_TOKEN')

# Database Connection
SERVER = os.getenv('DB_SERVER')
DATABASE = os.getenv('DB_NAME')
USERNAME = os.getenv('DB_USERNAME')
PASSWORD = os.getenv('DB_PASSWORD')
CONNECTION_STRING = f'DRIVER={{SQL Server}};SERVER={SERVER};DATABASE={DATABASE};UID={USERNAME};PWD={PASSWORD}'

# Timezone
SERVER_TZ = pytz.timezone('Asia/Jerusalem')

# File Status Constants
FILE_STATUS_PENDING = 0
FILE_STATUS_PROCESSED = 1
FILE_STATUS_ERROR = 2