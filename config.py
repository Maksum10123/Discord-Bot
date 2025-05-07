from dotenv import load_dotenv
import os
load_dotenv()
TOKEN = os.getenv("TOKEN")
APIKEY = os.getenv("APIKEY")
DB_FILENAME = "db.json"
