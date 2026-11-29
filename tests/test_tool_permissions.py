
from harness.tools.permissions import (
    ROLE_PERMISSIONS,
    has_permission,
)


def test_coding_agent_can_read():
    assert has_permission("read") is True


def test_coding_agent_can_write():
    assert has_permission("write") is True


def test_coding_agent_can_execute():
    assert has_permission("execute") is True


def test_coding_agent_cannot_overwrite():
    assert has_permission("overwrite") is False


def test_admin_can_overwrite():
    assert "overwrite" in ROLE_PERMISSIONS["admin"]
