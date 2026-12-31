

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReleaseWorkflowUploadMode(enum.StrEnum):
    UPLOAD = "upload"
    DEBUG = "debug"

    def visit(self, upload: typing.Callable[[], T_Result], debug: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReleaseWorkflowUploadMode.UPLOAD:
            return upload()
        if self is ReleaseWorkflowUploadMode.DEBUG:
            return debug()
