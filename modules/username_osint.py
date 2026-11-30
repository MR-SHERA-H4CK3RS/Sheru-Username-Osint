
from core.validator import validate_username
from core.engine import scan_username
from core.reporter import generate_report
from sites.username_sites import get_site_names


def choose_sites():
    """Let the user select all websites or specific websites."""

    site_names = get_site_names()

    print("\n[1] Scan all websites")
    print("[2] Select specific websites")
    print("[0] Cancel")

    choice = input("\nSelect an option: ").strip()

    if choice == "1":
        return None

    if choice == "0":
        return []

    if choice != "2":
        print("\n[!] Invalid option.")
        return []

    print("\n========== AVAILABLE WEBSITES ==========")

    for index, site in enumerate(site_names, start=1):
        print(f"[{index}] {site}")

    print("\nEnter website numbers separated by commas.")
    print("Example: 1,3,5")

    selection = input("\nYour selection: ").strip()

    if selection.lower() == "all":
        return None

    try:
        numbers = {
            int(item.strip())
            for item in selection.split(",")
        }

        if not numbers:
            print("\n[!] No websites selected.")
            return []

        if any(number < 1 or number > len(site_names)
               for number in numbers):
            print("\n[!] Invalid website number.")
            return []

        return [
            site_names[number - 1]
            for number in sorted(numbers)
        ]

    except ValueError:
        print("\n[!] Invalid selection format.")
        return []


def display_results(results):
    """Display scan results clearly."""

    print("\n========== SCAN RESULTS ==========")

    for result in results:
        website = result["website"]
        status = result["status"]
        url = result["url"]

        print(f"\nWebsite : {website}")
        print(f"Status  : {status}")

        if status == "UNVERIFIED":
            print("Note    : Candidate profile link; existence not confirmed.")
            print(f"Profile : {url}")

        elif status == "NOT FOUND":
            print("Note    : The website returned a 404 response.")

        elif status == "RATE LIMITED":
            print("Note    : The website is limiting requests.")

        elif status == "ACCESS RESTRICTED":
            print("Note    : The website restricted this request.")

        elif status == "TIMEOUT":
            print("Note    : The request timed out.")

        else:
            print("Note    : The result could not be verified.")


def run_username_osint():
    """Main username OSINT workflow."""

    print("\n========== USERNAME OSINT ==========")

    username_input = input("\nEnter username: ").strip()

    valid, message, username = validate_username(username_input)

    if not valid:
        print(f"\n[!] {message}")
        return

    print(f"\n[+] Username: {username}")
    print(f"[+] {message}")

    selected_sites = choose_sites()

    if selected_sites == []:
        print("\n[!] Scan cancelled.")
        return

    if selected_sites is None:
        print("\n[+] Scanning all enabled websites...")
    else:
        print(f"\n[+] Selected websites: {len(selected_sites)}")

    try:
        results = scan_username(
            username,
            selected_sites=selected_sites
        )

        if not results:
            print("\n[!] No websites were available to scan.")
            return

        display_results(results)

        print("\n[+] Generating reports...")

        report_paths = generate_report(username, results)

        print("\n========== REPORT SAVED ==========")
        print(f"TXT  : {report_paths['txt']}")
        print(f"JSON : {report_paths['json']}")

        print("\n[+] Scan completed.")

    except KeyboardInterrupt:
        print("\n\n[!] Scan interrupted by user.")

    except Exception as error:
        print(f"\n[!] An unexpected error occurred: {error}")


if __name__ == "__main__":
    try:
        run_username_osint()
    except KeyboardInterrupt:
        print("\n[!] Exiting...")
  
