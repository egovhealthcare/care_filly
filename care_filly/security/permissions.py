import enum

from care.security.permissions.base import PermissionController
from care.security.permissions.constants import Permission, PermissionContext
from care.security.roles.role import (
    ADMIN_ROLE,
    ADMINISTRATOR,
    DOCTOR_ROLE,
    FACILITY_ADMIN_ROLE,
    NURSE_ROLE,
    STAFF_ROLE,
)

FILLY_USER_ROLES = [
    DOCTOR_ROLE,
    NURSE_ROLE,
    STAFF_ROLE,
    ADMIN_ROLE,
    FACILITY_ADMIN_ROLE,
    ADMINISTRATOR,
]


class FillyPermissions(enum.Enum):
    can_use_filly = Permission(
        "Can Use Filly",
        "Allows recording an encounter and generating a filly draft",
        PermissionContext.FACILITY,
        FILLY_USER_ROLES,
    )


# Must run at import time: core builds its role-permission enum before any ready().
PermissionController.register_permission_handler(FillyPermissions)
