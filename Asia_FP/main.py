from authentication import login
from ml_model import predict_incident
from monitoring import get_system_status
from network import get_public_ip, check_internet
from notif import send_discord_alert

def staff_ui(user):
    print("\n=============================")
    print("       STAFF DASHBOARD       ")
    print("=============================")
    
    while True:
        print("\nOptions:")
        print("  [1] Report an Incident")
        print("  [2] Check System Status")
        print("  [3] Check Internet & IP")
        print("  [4] Logout")
        
        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            incident = input("\nDescribe the incident: ").strip()
            category = predict_incident(incident)
            print(f"\n🔍 Incident Category: {category}")

            system_status = get_system_status()
            ip = get_public_ip()

            send_discord_alert(incident, category, system_status, ip, user["email"])

        elif choice == "2":
            get_system_status()

        elif choice == "3":
            check_internet()
            get_public_ip()

        elif choice == "4":
            print("\n👋 Logging out of Staff Account...\n")
            break  # This breaks the Staff loop and returns to the Main menu
        else:
            print("❌ Invalid choice. Try again.")


def admin_ui(user):
    print("\n=============================")
    print("       ADMIN DASHBOARD       ")
    print("=============================")

    while True:
        print("\nOptions:")
        print("  [1] Report an Incident")
        print("  [2] Check System Status")
        print("  [3] Check Internet & IP")
        print("  [4] View All Incidents (Coming Soon)")
        print("  [5] Logout")

        choice = input("\nEnter choice: ").strip()

        if choice == "1":
            incident = input("\nDescribe the incident: ").strip()
            category = predict_incident(incident)
            print(f"\n🔍 Incident Category: {category}")

            system_status = get_system_status()
            ip = get_public_ip()

            send_discord_alert(incident, category, system_status, ip, user["email"])

        elif choice == "2":
            get_system_status()

        elif choice == "3":
            check_internet()
            get_public_ip()

        elif choice == "4":
            print("\n🚧 Feature coming soon!")

        elif choice == "5":
            print("\n👋 Logging out of Admin Account...\n")
            break  # This breaks the Admin loop and returns to the Main menu
        else:
            print("❌ Invalid choice. Try again.")


def main():
    while True:
        print("\n=============================")
        print("  INCIDENT MONITORING SYSTEM ")
        print("=============================")
        print("  [1] Log In")
        print("  [2] Turn Off System")
        print("=============================")

        choice = input("\nEnter choice: ").strip()

        if choice == "2":
            print("\n🔌 Shutting down the Incident Monitoring System... Goodbye!\n")
            break  # This breaks the Main loop and finally stops the script

        elif choice == "1":
            email = input("\nEmail: ").strip()
            password = input("Password: ").strip()

            user = login(email, password)

            if user["status"] == "success":
                if user["role"] == "admin":
                    admin_ui(user)
                else:
                    staff_ui(user)
            else:
                print(f"\n❌ Login failed: {user['error']}")
        
        else:
            print("\n❌ Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()