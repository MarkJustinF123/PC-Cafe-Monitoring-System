import requests

def get_public_ip():
    try:
        response = requests.get("https://api.ipify.org?format=json", timeout=5)
        data = response.json()
        ip = data["ip"]
        print(f"\n🌐 Public IP Address: {ip}")
        return ip
    except Exception as e:
        print(f"\n❌ Could not retrieve IP: {e}")
        return None

def check_internet():
    try:
        requests.get("https://www.google.com", timeout=5)
        print("✅ Internet connection is active.")
        return True
    except:
        print("❌ No internet connection.")
        return False
