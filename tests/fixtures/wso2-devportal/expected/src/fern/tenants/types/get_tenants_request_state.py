

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetTenantsRequestState(enum.StrEnum):
    ACTIVE = "active"
    INACTIVE = "inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetTenantsRequestState.ACTIVE:
            return active()
        if self is GetTenantsRequestState.INACTIVE:
            return inactive()
