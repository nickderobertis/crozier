

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReleaseWorkflowDuplicateDisposition(enum.StrEnum):
    ASK = "ask"
    BLOCK = "block"
    UPLOAD = "upload"

    def visit(
        self,
        ask: typing.Callable[[], T_Result],
        block: typing.Callable[[], T_Result],
        upload: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReleaseWorkflowDuplicateDisposition.ASK:
            return ask()
        if self is ReleaseWorkflowDuplicateDisposition.BLOCK:
            return block()
        if self is ReleaseWorkflowDuplicateDisposition.UPLOAD:
            return upload()
