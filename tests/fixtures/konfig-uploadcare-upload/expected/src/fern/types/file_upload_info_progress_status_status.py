

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FileUploadInfoProgressStatusStatus(enum.StrEnum):
    """
    The system is fetching/uploading the file.
    """

    PROGRESS = "progress"

    def visit(self, progress: typing.Callable[[], T_Result]) -> T_Result:
        if self is FileUploadInfoProgressStatusStatus.PROGRESS:
            return progress()
