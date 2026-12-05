

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeSessionTurnDetectionType(enum.StrEnum):
    """
    Type of turn detection, only `server_vad` is currently supported.
    """

    SERVER_VAD = "server_vad"

    def visit(self, server_vad: typing.Callable[[], T_Result]) -> T_Result:
        if self is RealtimeSessionTurnDetectionType.SERVER_VAD:
            return server_vad()
