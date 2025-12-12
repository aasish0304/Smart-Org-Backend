# app/db.py
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME", "master_db")

client = AsyncIOMotorClient(MONGODB_URI)

# This is the master database where metadata & admin users are stored
master_db = client[DB_NAME]
