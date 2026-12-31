

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValetudoVoicePackOperationStatusType(enum.StrEnum):
    IDLE = "idle"
    DOWNLOADING = "downloading"
    INSTALLING = "installing"
    ERROR = "error"

    def visit(
        self,
        idle: typing.Callable[[], T_Result],
        downloading: typing.Callable[[], T_Result],
        installing: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ValetudoVoicePackOperationStatusType.IDLE:
            return idle()
        if self is ValetudoVoicePackOperationStatusType.DOWNLOADING:
            return downloading()
        if self is ValetudoVoicePackOperationStatusType.INSTALLING:
            return installing()
        if self is ValetudoVoicePackOperationStatusType.ERROR:
            return error()
