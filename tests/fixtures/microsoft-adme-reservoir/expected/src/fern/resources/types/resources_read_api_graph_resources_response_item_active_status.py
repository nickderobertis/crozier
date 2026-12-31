

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ResourcesReadApiGraphResourcesResponseItemActiveStatus(enum.StrEnum):
    """
    Indicates if resource is active
    """

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResourcesReadApiGraphResourcesResponseItemActiveStatus.ACTIVE:
            return active()
        if self is ResourcesReadApiGraphResourcesResponseItemActiveStatus.INACTIVE:
            return inactive()
