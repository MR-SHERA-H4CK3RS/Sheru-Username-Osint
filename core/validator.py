
# ==========================================
# SHERU OSINT - Username Validator
# ==========================================

import re


MIN_USERNAME_LENGTH = 1
MAX_USERNAME_LENGTH = 64


def normalize_username(username):
    """Clean username input."""
    if not isinstance(username, str):
        return None

    return username.strip().lstrip("@").strip()


def validate_username(username):
    """
    Validate username format.

    Returns:
        tuple: (valid, message, normalized_username)
    """

    username = normalize_username(username)

    if not username:
        return False, "Username cannot be empty.", None

    if len(username) < MIN_USERNAME_LENGTH:
        return False, "Username is too short.", None

    if len(username) > MAX_USERNAME_LENGTH:
        return False, "Username is too long.", None

    if not re.fullmatch(r"[A-Za-z0-9_.-]+", username):
        return False, "Username contains unsupported characters.", None

    return True, "Username format is valid.", username
  
