

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CallRecordingState(enum.StrEnum):
    """
    Current state of a recording, available values: RECORDING - recording is in progress, READY - recording is ready, ERROR - error has occurred and recording can be broken
    """

    RECORDING = "RECORDING"
    READY = "READY"
    ERROR = "ERROR"

    def visit(
        self,
        recording: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CallRecordingState.RECORDING:
            return recording()
        if self is CallRecordingState.READY:
            return ready()
        if self is CallRecordingState.ERROR:
            return error()
