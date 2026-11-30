
# ==========================================
# SHERU OSINT - Username Website Database
# ==========================================

USERNAME_SITES = {
    "Telegram": {
        "url": "https://t.me/{username}",
        "enabled": True,
    },
    "Instagram": {
        "url": "https://www.instagram.com/{username}/",
        "enabled": True,
    },
    "Facebook": {
        "url": "https://www.facebook.com/{username}",
        "enabled": True,
    },
    "GitHub": {
        "url": "https://github.com/{username}",
        "enabled": True,
    },
    "YouTube": {
        "url": "https://www.youtube.com/@{username}",
        "enabled": True,
    },
    "Reddit": {
        "url": "https://www.reddit.com/user/{username}/",
        "enabled": True,
    },
    "Chess.com": {
        "url": "https://www.chess.com/member/{username}",
        "enabled": True,
    },
    "X (Twitter)": {
        "url": "https://x.com/{username}",
        "enabled": True,
    },
}


def get_all_sites():
    """Return all configured websites."""
    return USERNAME_SITES


def get_enabled_sites():
    """Return websites enabled for scanning."""
    return {
        name: details
        for name, details in USERNAME_SITES.items()
        if details["enabled"]
    }


def get_profile_url(site_name, username):
    """Generate a profile URL for a configured website."""
    site = USERNAME_SITES.get(site_name)

    if not site:
        return None

    return site["url"].format(username=username)


def get_site_names():
    """Return the configured website names."""
    return list(USERNAME_SITES.keys())
  
