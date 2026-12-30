

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UploadProgressUpdatePhase(enum.StrEnum):
    DOWNLOADING = "downloading"
    VALIDATING = "validating"
    IMPORTING = "importing"

    def visit(
        self,
        downloading: typing.Callable[[], T_Result],
        validating: typing.Callable[[], T_Result],
        importing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UploadProgressUpdatePhase.DOWNLOADING:
            return downloading()
        if self is UploadProgressUpdatePhase.VALIDATING:
            return validating()
        if self is UploadProgressUpdatePhase.IMPORTING:
            return importing()
