

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FileUploadInfoSuccessStatusStatus(enum.StrEnum):
    """
    The file has been fetched/uploaded successfully.
    """

    SUCCESS = "success"

    def visit(self, success: typing.Callable[[], T_Result]) -> T_Result:
        if self is FileUploadInfoSuccessStatusStatus.SUCCESS:
            return success()
