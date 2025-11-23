"""
Script to switch between Local MongoDB and MongoDB Atlas
"""
import sys

def update_env(use_atlas=True):
    """Update .env file to use Atlas or Local MongoDB"""
    
    with open('.env', 'r') as f:
        lines = f.readlines()
    
    new_lines = []
    for line in lines:
        # Handle Atlas URI
        if 'mongodb+srv://' in line:
            if use_atlas:
                # Uncomment Atlas
                new_lines.append(line.replace('# MONGO_URI=mongodb+srv://', 'MONGO_URI=mongodb+srv://'))
            else:
                # Comment Atlas
                if not line.strip().startswith('#'):
                    new_lines.append('# ' + line)
                else:
                    new_lines.append(line)
        # Handle Local URI
        elif 'mongodb://localhost' in line:
            if use_atlas:
                # Comment Local
                if not line.strip().startswith('#'):
                    new_lines.append('# ' + line)
                else:
                    new_lines.append(line)
            else:
                # Uncomment Local
                new_lines.append(line.replace('# MONGO_URI=mongodb://localhost', 'MONGO_URI=mongodb://localhost'))
        else:
            new_lines.append(line)
    
    with open('.env', 'w') as f:
        f.writelines(new_lines)
    
    if use_atlas:
        print("✅ Switched to MongoDB Atlas (Cloud)")
        print("⚠️  Note: Requires Python 3.11 or lower")
        print("📍 Data will be stored in: cluster0.tlai31h.mongodb.net")
    else:
        print("✅ Switched to Local MongoDB (MongoDB Compass)")
        print("📍 Data will be stored in: localhost:27017")
    
    print("\n🔄 Restart your application for changes to take effect")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        choice = sys.argv[1].lower()
        if choice in ['atlas', 'cloud']:
            update_env(use_atlas=True)
        elif choice in ['local', 'compass']:
            update_env(use_atlas=False)
        else:
            print("Usage: python switch_mongodb.py [atlas|local]")
    else:
        print("🔄 MongoDB Configuration Switcher")
        print("\nCurrent setup:")
        with open('.env', 'r') as f:
            for line in f:
                if 'MONGO_URI=' in line and not line.strip().startswith('#'):
                    if 'mongodb+srv' in line:
                        print("  📡 Using: MongoDB Atlas (Cloud)")
                    else:
                        print("  💻 Using: Local MongoDB")
        
        print("\nTo switch:")
        print("  python switch_mongodb.py atlas   # Use MongoDB Atlas")
        print("  python switch_mongodb.py local   # Use Local MongoDB")
