
# ==========================================
# SHERU OSINT - Report Generator
# ==========================================

import os
import json
from datetime import datetime

from config import REPORT_DIR, PROJECT_NAME


def generate_report(username, results):
    """Generate TXT and JSON scan reports."""

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    os.makedirs(REPORT_DIR, exist_ok=True)

    base_name = f"{username}_{timestamp}"

    txt_path = os.path.join(
        REPORT_DIR,
        f"{base_name}.txt"
    )

    json_path = os.path.join(
        REPORT_DIR,
        f"{base_name}.json"
    )

    report_data = {
        "project": PROJECT_NAME,
        "username": username,
        "scan_time": datetime.now().isoformat(timespec="seconds"),
        "total_sites_checked": len(results),
        "results": results
    }

    # Save JSON report
    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(report_data, file, indent=4)

    # Save TXT report
    with open(txt_path, "w", encoding="utf-8") as file:

        file.write("=" * 55 + "\n")
        file.write(f"       {PROJECT_NAME} - SCAN REPORT\n")
        file.write("=" * 55 + "\n\n")

        file.write(f"Username: {username}\n")
        file.write(f"Scan Time: {report_data['scan_time']}\n")
        file.write(f"Websites Checked: {len(results)}\n\n")

        file.write("-" * 55 + "\n")

        for result in results:
            file.write(
                f"\nWebsite: {result['website']}\n"
            )

            file.write(
                f"Status: {result['status']}\n"
            )

            file.write(
                f"Profile: {result['url'] or 'Unavailable'}\n"
            )

            file.write(
                f"HTTP Status: {result['http_status'] or 'N/A'}\n"
            )

            file.write("-" * 55 + "\n")

        file.write("\nEnd of Report\n")

    return {
        "txt": txt_path,
        "json": json_path
  }
  
