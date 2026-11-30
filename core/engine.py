
# ==========================================
# SHERU OSINT - Scanning Engine
# ==========================================

from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

from config import REQUEST_TIMEOUT, MAX_WORKERS
from sites.username_sites import get_enabled_sites


HEADERS = {
    "User-Agent": "SHERU-OSINT/1.0 (Public Profile Research)"
}


def check_website(site_name, site_details, username):
    """Check a configured public profile URL."""

    profile_url = site_details["url"].format(username=username)

    try:
        response = requests.get(
            profile_url,
            headers=HEADERS,
            timeout=REQUEST_TIMEOUT,
            allow_redirects=True
        )

        if response.status_code == 200:
            status = "UNVERIFIED"

        elif response.status_code == 404:
            status = "NOT FOUND"

        elif response.status_code == 429:
            status = "RATE LIMITED"

        elif response.status_code in (401, 403):
            status = "ACCESS RESTRICTED"

        else:
            status = "UNVERIFIED"

        return {
            "website": site_name,
            "status": status,
            "url": profile_url,
            "http_status": response.status_code
        }

    except requests.Timeout:
        status = "TIMEOUT"

    except requests.RequestException:
        status = "ERROR"

    return {
        "website": site_name,
        "status": status,
        "url": profile_url,
        "http_status": None
    }


def scan_username(username, selected_sites=None):
    """Scan configured websites for a username."""

    sites = get_enabled_sites()

    if selected_sites is not None:
        sites = {
            name: details
            for name, details in sites.items()
            if name in selected_sites
        }

    results = []

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:

        futures = {
            executor.submit(
                check_website,
                name,
                details,
                username
            ): name
            for name, details in sites.items()
        }

        for future in as_completed(futures):
            try:
                results.append(future.result())

            except Exception:
                results.append({
                    "website": futures[future],
                    "status": "ERROR",
                    "url": None,
                    "http_status": None
                })

    return results
      
