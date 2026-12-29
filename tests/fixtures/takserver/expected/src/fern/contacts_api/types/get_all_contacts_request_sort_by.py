

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAllContactsRequestSortBy(enum.StrEnum):
    CALLSIGN = "CALLSIGN"
    UID = "UID"

    def visit(self, callsign: typing.Callable[[], T_Result], uid: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetAllContactsRequestSortBy.CALLSIGN:
            return callsign()
        if self is GetAllContactsRequestSortBy.UID:
            return uid()
