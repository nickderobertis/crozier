

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeResponseObject(enum.StrEnum):
    """
    The object type, must be `realtime.response`.
    """

    REALTIME_RESPONSE = "realtime.response"

    def visit(self, realtime_response: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeResponseObject.REALTIME_RESPONSE:
            return realtime_response()
