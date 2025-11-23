from typing import Optional
import ssl

from flask import current_app, g
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError


def get_client() -> MongoClient:
    """Return the shared Mongo client for the current application context."""
    if "mongo_client" not in g:
        mongo_uri = current_app.config["MONGO_URI"]
        
        # Workaround for Python 3.12 SSL issues on Windows
        # Configure client for MongoDB Atlas with increased timeouts and retry logic
        g.mongo_client = MongoClient(
            mongo_uri,
            serverSelectionTimeoutMS=60000,  # Increased to 60s for very slow connections
            connectTimeoutMS=60000,          # Increased to 60s
            socketTimeoutMS=60000,           # Increased to 60s
            maxPoolSize=10,                  # Connection pool size
            retryWrites=True,                # Retry failed writes
            retryReads=True,                 # Retry failed reads
            tlsAllowInvalidCertificates=True,  # Temporary workaround for Python 3.12
        )
        
        # Test the connection
        try:
            g.mongo_client.admin.command('ping')
            print("✅ MongoDB Atlas connected successfully!")
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            print(f"❌ MongoDB connection failed: {e}")
            print("💡 Check: 1) Internet connection 2) IP whitelisted in MongoDB Atlas 3) Credentials correct")
            raise
    return g.mongo_client


def get_db():
    """Return the database defined in the Mongo URI."""
    client = get_client()
    return client.get_database()


def close_db(e: Optional[BaseException] = None):
    """Close the Mongo client when the app context is torn down."""
    client: Optional[MongoClient] = g.pop("mongo_client", None)
    if client is not None:
        client.close()


