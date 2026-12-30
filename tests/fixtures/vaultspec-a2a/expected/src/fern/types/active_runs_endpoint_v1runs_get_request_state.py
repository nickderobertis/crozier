

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActiveRunsEndpointV1RunsGetRequestState(enum.StrEnum):
    ACTIVE = "active"
    ALL = "all"

    def visit(self, active: typing.Callable[[], T_Result], all_: typing.Callable[[], T_Result]) -> T_Result:
        if self is ActiveRunsEndpointV1RunsGetRequestState.ACTIVE:
            return active()
        if self is ActiveRunsEndpointV1RunsGetRequestState.ALL:
            return all_()
