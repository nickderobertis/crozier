

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ResourcesReadApiListResourcesResponseItemActiveStatus(enum.StrEnum):
    """
    Indicates if resource is active
    """

    ACTIVE = "Active"
    INACTIVE = "Inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResourcesReadApiListResourcesResponseItemActiveStatus.ACTIVE:
            return active()
        if self is ResourcesReadApiListResourcesResponseItemActiveStatus.INACTIVE:
            return inactive()
