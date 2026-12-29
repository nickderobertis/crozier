

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormIntegrationStatus(enum.StrEnum):
    """
    Whether the integration is active.
    """

    ACTIVE = "active"
    INACTIVE = "inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is FormIntegrationStatus.ACTIVE:
            return active()
        if self is FormIntegrationStatus.INACTIVE:
            return inactive()
