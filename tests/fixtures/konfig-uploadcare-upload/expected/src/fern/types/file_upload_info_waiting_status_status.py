

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FileUploadInfoWaitingStatusStatus(enum.StrEnum):
    """
    The system is preparing to handle the request.
    """

    WAITING = "waiting"

    def visit(self, waiting: typing.Callable[[], T_Result]) -> T_Result:
        if self is FileUploadInfoWaitingStatusStatus.WAITING:
            return waiting()
