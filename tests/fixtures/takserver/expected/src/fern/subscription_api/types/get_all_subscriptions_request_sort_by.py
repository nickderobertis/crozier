

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAllSubscriptionsRequestSortBy(enum.StrEnum):
    CALLSIGN = "CALLSIGN"
    UID = "UID"

    def visit(self, callsign: typing.Callable[[], T_Result], uid: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetAllSubscriptionsRequestSortBy.CALLSIGN:
            return callsign()
        if self is GetAllSubscriptionsRequestSortBy.UID:
            return uid()
