import os
import requests
from dotenv import load_dotenv

load_dotenv()

print("=" * 50)
print("   🔍 INTEGRATION CHECKER — Asia_FP System")
print("=" * 50)

all_passed = True

# ─────────────────────────────────────────
# ✅ CHECK 1 — .env Variables
# ─────────────────────────────────────────
print("\n📁 CHECK 1: Environment Variables (.env)")
FIREBASE_API_KEY = os.getenv("FIREBASE_API_KEY")
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")

if FIREBASE_API_KEY:
    print("  ✅ FIREBASE_API_KEY — Found!")
else:
    print("  ❌ FIREBASE_API_KEY — NOT FOUND! Check your .env file.")
    all_passed = False

if DISCORD_WEBHOOK_URL:
    print("  ✅ DISCORD_WEBHOOK_URL — Found!")
else:
    print("  ❌ DISCORD_WEBHOOK_URL — NOT FOUND! Check your .env file.")
    all_passed = False

# ─────────────────────────────────────────
# ✅ CHECK 2 — Internet Connection
# ─────────────────────────────────────────
print("\n🌐 CHECK 2: Internet Connection")
try:
    response = requests.get("https://www.google.com", timeout=5)
    if response.status_code == 200:
        print("  ✅ Internet — Connected!")
    else:
        print("  ⚠️  Internet — Connected but unusual response.")
except Exception:
    print("  ❌ Internet — NOT CONNECTED! Check your network.")
    all_passed = False

# ─────────────────────────────────────────
# ✅ CHECK 3 — ipify API (Public IP)
# ─────────────────────────────────────────
print("\n🌍 CHECK 3: ipify API (Public IP Address)")
try:
    ip_response = requests.get("https://api.ipify.org?format=json", timeout=5)
    ip = ip_response.json().get("ip")
    print(f"  ✅ ipify API — Working! Your IP: {ip}")
except Exception as e:
    print(f"  ❌ ipify API — FAILED! Error: {e}")
    all_passed = False

# ─────────────────────────────────────────
# ✅ CHECK 4 — Firebase Authentication
# ─────────────────────────────────────────
print("\n🔐 CHECK 4: Firebase Authentication")
if FIREBASE_API_KEY:
    try:
        url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={FIREBASE_API_KEY}"
        payload = {
            "email": "test_invalid@test.com",
            "password": "wrongpassword",
            "returnSecureToken": True
        }
        res = requests.post(url, json=payload, timeout=5)
        data = res.json()

        # Firebase returns EMAIL_NOT_FOUND or INVALID_PASSWORD = API is reachable!
        if "error" in data:
            error_msg = data["error"]["message"]
            if error_msg in ["EMAIL_NOT_FOUND", "INVALID_PASSWORD", 
                             "INVALID_LOGIN_CREDENTIALS", "TOO_MANY_ATTEMPTS_TRY_LATER"]:
                print("  ✅ Firebase — Reachable & API Key is VALID!")
            else:
                print(f"  ⚠️  Firebase — Unexpected error: {error_msg}")
        else:
            print("  ✅ Firebase — Connected!")
    except Exception as e:
        print(f"  ❌ Firebase — FAILED! Error: {e}")
        all_passed = False
else:
    print("  ⏭️  Firebase — SKIPPED (No API Key found)")

# ─────────────────────────────────────────
# ✅ CHECK 5 — Discord Webhook
# ─────────────────────────────────────────
print("\n🔔 CHECK 5: Discord Webhook")
if DISCORD_WEBHOOK_URL:
    try:
        test_message = {
            "embeds": [{
                "title": "🔍 Integration Test",
                "description": "✅ Discord Webhook is working! — Asia_FP System Check",
                "color": 3066993  # Green
            }]
        }
        res = requests.post(DISCORD_WEBHOOK_URL, json=test_message, timeout=5)
        if res.status_code == 204:
            print("  ✅ Discord Webhook — Working! Check your Discord channel.")
        else:
            print(f"  ❌ Discord Webhook — FAILED! Status code: {res.status_code}")
            all_passed = False
    except Exception as e:
        print(f"  ❌ Discord Webhook — FAILED! Error: {e}")
        all_passed = False
else:
    print("  ⏭️  Discord Webhook — SKIPPED (No URL found)")

# ─────────────────────────────────────────
# ✅ CHECK 6 — psutil (System Monitoring)
# ─────────────────────────────────────────
print("\n💻 CHECK 6: psutil (System Monitoring)")
try:
    import psutil
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    print(f"  ✅ psutil — Working!")
    print(f"     CPU Usage    : {cpu}%")
    print(f"     RAM Usage    : {ram.percent}%")
    print(f"     RAM Available: {round(ram.available / (1024**3), 2)} GB")
except Exception as e:
    print(f"  ❌ psutil — FAILED! Error: {e}")
    all_passed = False

# ─────────────────────────────────────────
# ✅ CHECK 7 — ML Model
# ─────────────────────────────────────────
print("\n🤖 CHECK 7: Machine Learning Model")
try:
    from ml_model import predict_incident
    result = predict_incident("no internet connection")
    print(f"  ✅ ML Model — Working!")
    print(f"     Test Input  : 'no internet connection'")
    print(f"     Prediction  : {result}")
except Exception as e:
    print(f"  ❌ ML Model — FAILED! Error: {e}")
    all_passed = False

# ─────────────────────────────────────────
# FINAL RESULT
# ─────────────────────────────────────────
print("\n" + "=" * 50)
if all_passed:
    print("  🎉 ALL CHECKS PASSED! System is ready to run.")
else:
    print("  ⚠️  SOME CHECKS FAILED! Please fix the errors above.")
print("=" * 50 + "\n")