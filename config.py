
# ==========================================
# SHERU OSINT - Configuration
# ==========================================

import os

PROJECT_NAME = "SHERU OSINT"
VERSION = "1.0.0"

# Scanner settings
REQUEST_TIMEOUT = 15
MAX_WORKERS = 5

# Report settings
REPORT_DIR = "reports"
REPORT_FORMAT = "txt"

# Create reports directory if missing
os.makedirs(REPORT_DIR, exist_ok=True)


# ==========================================
# USERNAME OSINT - WEBSITE DATABASE
# ==========================================

USERNAME_SITES = {
    "Telegram": {
        "url": "https://t.me/{username}",
        "enabled": True
    },

    "Instagram": {
        "url": "https://www.instagram.com/{username}/",
        "enabled": True
    },

    "Facebook": {
        "url": "https://www.facebook.com/{username}",
        "enabled": True
    },

    "GitHub": {
        "url": "https://github.com/{username}",
        "enabled": True
    },

    "YouTube": {
        "url": "https://www.youtube.com/@{username}",
        "enabled": True
    },

    "Reddit": {
        "url": "https://www.reddit.com/user/{username}/",
        "enabled": True
    },

    "Chess.com": {
        "url": "https://www.chess.com/member/{username}",
        "enabled": True
    },

    "X (Twitter)": {
        "url": "https://x.com/{username}",
        "enabled": True
    }
}


def get_enabled_sites():
    """Return all enabled username websites."""
    return {
        name: details
        for name, details in USERNAME_SITES.items()
        if details["enabled"]
    }


def get_site_count():
    """Return total number of enabled websites."""
    return len(get_enabled_sites())
