"""
Quick script to test MongoDB connection.
"""

import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError, ConfigurationError

load_dotenv()

mongo_uri = os.getenv("MONGO_URI")

print("="*60)
print("MONGODB CONNECTION TEST")
print("="*60)

if not mongo_uri:
    print("❌ ERROR: MONGO_URI not found in .env file")
    exit(1)

print(f"\n✅ Connection string found")
print(f"URI preview: {mongo_uri[:30]}...{mongo_uri[-20:]}")

print("\n⏳ Attempting to connect to MongoDB...")
print("(This may take up to 30 seconds...)\n")

try:
    # Try to connect with a shorter timeout for testing
    client = MongoClient(mongo_uri, serverSelectionTimeoutMS=10000)
    
    # Force connection attempt
    client.admin.command('ping')
    
    print("✅ SUCCESS! Connected to MongoDB!")
    
    # Get database info
    db = client.get_database()
    print(f"\n📊 Database: {db.name}")
    
    # List collections
    collections = db.list_collection_names()
    print(f"📁 Collections: {', '.join(collections) if collections else 'None yet'}")
    
    # Count users
    user_count = db.users.count_documents({})
    print(f"👥 Users: {user_count}")
    
    # Count events
    event_count = db.events.count_documents({})
    print(f"📅 Events: {event_count}")
    
    print("\n✅ Your MongoDB connection is working perfectly!")
    
except ServerSelectionTimeoutError:
    print("❌ CONNECTION TIMEOUT!")
    print("\nPossible causes:")
    print("1. ❌ Your IP address is not whitelisted in MongoDB Atlas")
    print("   → Go to: https://cloud.mongodb.com/")
    print("   → Network Access → Add IP Address")
    print("   → Allow Access from Anywhere (for testing)")
    print()
    print("2. ❌ No internet connection")
    print("   → Check your internet")
    print()
    print("3. ❌ MongoDB Atlas cluster is paused")
    print("   → Go to: https://cloud.mongodb.com/")
    print("   → Check if cluster is Active")
    print()
    print("4. ❌ Firewall blocking connection")
    print("   → Check Windows Firewall settings")
    
except ConfigurationError as e:
    print(f"❌ CONFIGURATION ERROR: {str(e)}")
    print("\nCheck your MONGO_URI in .env file")
    
except Exception as e:
    print(f"❌ ERROR: {str(e)}")
    print("\nUnexpected error occurred")

print("\n" + "="*60)
print("Test complete!")
print("="*60)
