

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ResourcesReadApiListTargetsResponseItemActiveStatus(enum.StrEnum):
    """
    Indicates if resource is active
    """

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResourcesReadApiListTargetsResponseItemActiveStatus.ACTIVE:
            return active()
        if self is ResourcesReadApiListTargetsResponseItemActiveStatus.INACTIVE:
            return inactive()
