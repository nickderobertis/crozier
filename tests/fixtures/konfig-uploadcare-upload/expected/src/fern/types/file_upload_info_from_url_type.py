

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FileUploadInfoFromUrlType(enum.StrEnum):
    FILE_INFO = "file_info"

    def visit(self, file_info: typing.Callable[[], T_Result]) -> T_Result:
        if self is FileUploadInfoFromUrlType.FILE_INFO:
            return file_info()
