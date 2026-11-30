
import os

VERSION = "1.0.0"


BANNER = r"""
  ____  _   _ _____ ____  _   _   ___  ____  _   _
 / ___|| | | | ____|  _ \| | | | / _ \|  _ \| | | |
 \___ \| |_| |  _| | |_) | | | | | | | | |_) | | | |
  ___) |  _  | |___|  _ <| |_| | | |_| |  __/| |_| |
 |____/|_| |_|_____|_| \_\\___/   \___/|_|    \___/
 
          S H E R U   O S I N T
"""


def clear_screen():
    os.system("clear")


def show_banner():
    print("\033[96m" + BANNER + "\033[0m")
    print(f"             Version {VERSION}")
    print("        Public Information Research Tool")
    print("=" * 55)


def username_menu():
    from modules.username_osint import run_username_osint

    while True:
        print("\n========== USERNAME OSINT ==========")
        print("[1] Scan all websites")
        print("[2] Select specific websites")
        print("[0] Back to main menu")

        choice = input("\nSelect an option: ").strip()

        if choice in ("1", "2"):
            # The scanner asks which websites to use.
            # Option 1 scans all; option 2 allows selection.
            run_username_osint()

        elif choice == "0":
            break

        else:
            print("\n[!] Invalid option.")


def about():
    print("\n========== ABOUT SHERU OSINT ==========")
    print(f"Version: {VERSION}")
    print("A public-profile research tool.")
    print("Uses publicly accessible profile URLs.")
    print("\nUse responsibly and respect website rules.")


def main_menu():
    while True:
        clear_screen()
        show_banner()

        print("\n[1] Username OSINT")
        print("[2] Phone Number OSINT (Under Development)")
        print("[3] About")
        print("[0] Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            username_menu()

        elif choice == "2":
            print("\n[!] Phone Number OSINT is not available yet.")
            input("\nPress Enter to continue...")

        elif choice == "3":
            about()
            input("\nPress Enter to continue...")

        elif choice == "0":
            print("\n[+] Exiting SHERU OSINT...")
            break

        else:
            print("\n[!] Invalid option.")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n[!] SHERU OSINT stopped.")
