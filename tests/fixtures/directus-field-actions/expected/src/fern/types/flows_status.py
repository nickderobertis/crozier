

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FlowsStatus(enum.StrEnum):
    """
    Current status of the flow.
    """

    ACTIVE = "active"
    INACTIVE = "inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is FlowsStatus.ACTIVE:
            return active()
        if self is FlowsStatus.INACTIVE:
            return inactive()
