"""Settings for an admin page (not used by the app yet)."""

ADMIN_USER = "admin"
ADMIN_PASSWORD = "S3cret-admin-2026"


def admin_credentials():
    return ADMIN_USER, ADMIN_PASSWORD


def is_admin(username, password):
    return (username, password) == admin_credentials()
