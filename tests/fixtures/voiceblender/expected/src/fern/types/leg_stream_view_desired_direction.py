

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LegStreamViewDesiredDirection(enum.StrEnum):
    """
    Direction requested by the application. Survives hold/unhold, unlike the negotiated direction.
    """

    SENDRECV = "sendrecv"
    SENDONLY = "sendonly"
    RECVONLY = "recvonly"
    INACTIVE = "inactive"

    def visit(
        self,
        sendrecv: typing.Callable[[], T_Result],
        sendonly: typing.Callable[[], T_Result],
        recvonly: typing.Callable[[], T_Result],
        inactive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LegStreamViewDesiredDirection.SENDRECV:
            return sendrecv()
        if self is LegStreamViewDesiredDirection.SENDONLY:
            return sendonly()
        if self is LegStreamViewDesiredDirection.RECVONLY:
            return recvonly()
        if self is LegStreamViewDesiredDirection.INACTIVE:
            return inactive()
