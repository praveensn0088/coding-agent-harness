
ROLE_PERMISSIONS = {
    "coding_agent": {
        "read",
        "write",
        "execute",
    },
    "admin": {
        "read",
        "write",
        "overwrite",
        "execute",
    },
}

CURRENT_ROLE = "coding_agent"


def has_permission(permission: str) -> bool:
    """Check whether the current agent role has a permission."""

    granted_permissions = ROLE_PERMISSIONS.get(CURRENT_ROLE, set())

    return permission in granted_permissions
