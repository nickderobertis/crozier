

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FileUploadInfoErrorStatusStatus(enum.StrEnum):
    """
    The system failed to fetch and/or upload the file.
    """

    ERROR = "error"

    def visit(self, error: typing.Callable[[], T_Result]) -> T_Result:
        if self is FileUploadInfoErrorStatusStatus.ERROR:
            return error()
