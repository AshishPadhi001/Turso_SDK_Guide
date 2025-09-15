# client.py
import os
from dotenv import load_dotenv
import libsql


# Load DB connection details
load_dotenv()
url   = os.getenv("TEST_DB_URL")
token = os.getenv("TEST_DB_TOKEN")

# Connect to local replica + sync
#Instead of "test.db" can write anything for local replica if you dont write that then local replica wont get created bu then dont use conn.sync()
conn = libsql.connect("test.db", sync_url=url, auth_token=token)