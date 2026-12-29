

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationSettingsObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    ORGANIZATION_SETTINGS = "organization_settings"

    def visit(self, organization_settings: typing.Callable[[], T_Result]) -> T_Result:
        if self is OrganizationSettingsObject.ORGANIZATION_SETTINGS:
            return organization_settings()
