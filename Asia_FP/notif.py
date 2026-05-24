import requests
import os
from dotenv import load_dotenv

load_dotenv()

DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")

def send_discord_alert(incident, category, system_status, ip_address, user_email):
    if not DISCORD_WEBHOOK_URL:
        print("❌ Discord Webhook URL not set in .env")
        return

    message = {
        "embeds": [
            {
                "title": "🚨 Incident Alert",
                "color": 16711680,  # Red
                "fields": [
                    {"name": "👤 Reported By", "value": user_email, "inline": True},
                    {"name": "📋 Category", "value": category, "inline": True},
                    {"name": "📝 Description", "value": incident, "inline": False},
                    {"name": "🌐 IP Address", "value": ip_address or "Unknown", "inline": True},
                    {"name": "💻 CPU Usage", "value": system_status["cpu_usage"], "inline": True},
                    {"name": "🧠 RAM Usage", "value": system_status["ram_percent"], "inline": True},
                ]
            }
        ]
    }

    response = requests.post(DISCORD_WEBHOOK_URL, json=message)

    if response.status_code == 204:
        print("✅ Discord alert sent successfully!")
    else:
        print(f"❌ Failed to send Discord alert. Status: {response.status_code}")
