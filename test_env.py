import os
from dotenv import load_dotenv

# Load .env
load_dotenv()

print("="*60)
print("🔍 Testing .env File")
print("="*60)

# Test API key
api_key = os.getenv('GOOGLE_API_KEY')
if api_key:
    print(f"✅ GOOGLE_API_KEY: Found ({api_key[:20]}...)")
else:
    print("❌ GOOGLE_API_KEY: NOT FOUND")

# Test MySQL password
pwd = os.getenv('MYSQL_PASSWORD')
if pwd:
    print(f"✅ MYSQL_PASSWORD: Found (length: {len(pwd)})")
else:
    print("❌ MYSQL_PASSWORD: NOT FOUND")

print("="*60)