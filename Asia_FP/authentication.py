import requests
import os
from dotenv import load_dotenv

load_dotenv(override=True)

FIREBASE_API_KEY = os.getenv("FIREBASE_API_KEY")

def login(email, password):
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={FIREBASE_API_KEY}"
    payload = {
        "email": email,
        "password": password,
        "returnSecureToken": True
    }

    response = requests.post(url, json=payload)
    data = response.json()

    if "idToken" in data:
        # Determine role based on email
        if "admin" in email.lower():
            print("\n=============================")
            print("  Welcome, Admin! 👑")
            print("  You have full system access.")
            print("=============================\n")
            return {"status": "success", "role": "admin", "token": data["idToken"], "email": email}
        else:
            print("\n=============================")
            print("  Welcome, Staff! 👷")
            print("  You are now logged in.")
            print("=============================\n")
            return {"status": "success", "role": "staff", "token": data["idToken"], "email": email}
    else:
        error = data.get("error", {}).get("message", "Unknown error")
        print(f"\n❌ Login Failed: {error}\n")
        return {"status": "failed", "error": error}