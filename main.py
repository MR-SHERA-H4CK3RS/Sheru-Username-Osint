
import os
import sys
import time

# SHERU OSINT - Main Interface

VERSION = "1.0.0"

BANNER = r"""
  ███████╗██╗  ██╗███████╗██████╗ ██╗   ██╗
  ██╔════╝██║  ██║██╔════╝██╔══██╗██║   ██║
  ███████╗███████║█████╗  ██████╔╝██║   ██║
  ╚════██║██╔══██║██╔══╝  ██╔══██╗╚██╗ ██╔╝
  ███████║██║  ██║███████╗██║  ██║ ╚████╔╝
  ╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝  ╚═══╝

           S H E R U   O S I N T
"""

def clear_screen():
    os.system("clear" if os.name != "nt" else "cls")


def show_banner():
    print("\033[1;36m" + BANNER + "\033[0m")
    print(f"             Version: {VERSION}")
    print("       Open-Source Intelligence Tool")
    print("\033[1;34m" + "=" * 53 + "\033[0m")


def main_menu():
    while True:
        clear_screen()
        show_banner()

        print("\n[ MAIN MENU ]\n")
        print("[1] Username OSINT")
        print("[2] Phone Number OSINT")
        print("[3] About SHERU OSINT")
        print("[0] Exit")

        print("\n" + "-" * 53)

        choice = input("\n[SHERU] Select an option: ").strip()

        if choice == "1":
            username_menu()

        elif choice == "2":
            clear_screen()
            show_banner()
            print("\n[!] Phone OSINT is under development.")
            input("\nPress Enter to return...")

        elif choice == "3":
            about()

        elif choice == "0":
            print("\n[SHERU] Exiting...")
            sys.exit(0)

        else:
            print("\n[!] Invalid selection.")
            time.sleep(1)


def username_menu():
    while True:
        clear_screen()
        show_banner()

        print("\n[ USERNAME OSINT ]\n")
        print("[1] Scan all websites")
        print("[2] Custom website selection")
        print("[0] Back to main menu")

        choice = input("\n[SHERU] Select an option: ").strip()

        if choice == "1":
            print("\n[!] Username scanner will be connected soon.")
            input("\nPress Enter to return...")

        elif choice == "2":
            print("\n[!] Custom scanner will be connected soon.")
            input("\nPress Enter to return...")

        elif choice == "0":
            break

        else:
            print("\n[!] Invalid selection.")
            time.sleep(1)


def about():
    clear_screen()
    show_banner()

    print("\n[ ABOUT ]\n")
    print("Project : SHERU OSINT")
    print("Version : " + VERSION)
    print("Language: Python")
    print("Purpose : Public-source intelligence research")
    print("\nThis tool is intended for lawful,")
    print("privacy-respecting OSINT research.")

    input("\nPress Enter to return...")


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n[SHERU] Interrupted. Goodbye!")
        sys.exit(0)
  
