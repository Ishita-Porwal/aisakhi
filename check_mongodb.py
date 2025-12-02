"""
Quick script to check MongoDB connection
"""
from pymongo import MongoClient
import sys

def check_mongodb():
    print("=" * 50)
    print("MongoDB Connection Test")
    print("=" * 50)
    
    # Try local MongoDB
    try:
        print("\n[1] Trying local MongoDB (localhost:27017)...")
        client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=3000)
        client.server_info()
        print("✅ SUCCESS: Local MongoDB is running!")
        print(f"   Databases: {client.list_database_names()}")
        client.close()
        return True
    except Exception as e:
        print(f"❌ FAILED: {str(e)}")
        print("\n   MongoDB is NOT running locally.")
        print("\n   To start MongoDB:")
        print("   - Windows: Run 'net start MongoDB' or 'mongod' in terminal")
        print("   - Or use MongoDB Atlas (cloud): https://www.mongodb.com/cloud/atlas")
        return False

if __name__ == "__main__":
    success = check_mongodb()
    
    if not success:
        print("\n" + "=" * 50)
        print("SETUP OPTIONS:")
        print("=" * 50)
        print("\nOption 1: Install MongoDB Locally")
        print("  Download: https://www.mongodb.com/try/download/community")
        print("\nOption 2: Use MongoDB Atlas (Free Cloud)")
        print("  1. Sign up: https://www.mongodb.com/cloud/atlas")
        print("  2. Create free cluster")
        print("  3. Get connection string")
        print("  4. Update MONGO_URI in app.py")
        print("\n" + "=" * 50)
        sys.exit(1)
    else:
        print("\n✅ You're all set! MongoDB is ready.")
        print("   Run: python app.py")
        sys.exit(0)
