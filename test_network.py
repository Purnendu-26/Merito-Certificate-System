"""
Test network connectivity to MongoDB Atlas
"""

import socket
import os
from dotenv import load_dotenv

load_dotenv()

print("="*60)
print("NETWORK CONNECTIVITY TEST")
print("="*60)

# Test DNS resolution
print("\n1. Testing DNS resolution...")
try:
    host = "cluster0.tlai31h.mongodb.net"
    ip = socket.gethostbyname(host)
    print(f"✅ DNS works: {host} → {ip}")
except Exception as e:
    print(f"❌ DNS failed: {e}")

# Test port connectivity
print("\n2. Testing MongoDB port (27017)...")
try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(10)
    result = sock.connect_ex(('cluster0.tlai31h.mongodb.net', 27017))
    sock.close()
    
    if result == 0:
        print("✅ Port 27017 is reachable")
    else:
        print(f"❌ Port 27017 is blocked (error code: {result})")
        print("\nPossible issues:")
        print("- Firewall blocking MongoDB port")
        print("- Antivirus blocking connection")
        print("- Network restrictions")
except Exception as e:
    print(f"❌ Connection test failed: {e}")

# Test internet connectivity
print("\n3. Testing general internet...")
try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)
    sock.connect(('8.8.8.8', 53))  # Google DNS
    sock.close()
    print("✅ Internet connection works")
except Exception as e:
    print(f"❌ No internet: {e}")

print("\n" + "="*60)
print("RECOMMENDATIONS:")
print("="*60)

print("""
If port 27017 is blocked:
1. Check Windows Firewall settings
2. Check antivirus settings
3. Try using a VPN
4. Contact your network administrator

Alternative: Use local MongoDB instead:
1. Install MongoDB Compass
2. Update .env:
   MONGO_URI=mongodb://localhost:27017/merito_db
""")

print("="*60)
