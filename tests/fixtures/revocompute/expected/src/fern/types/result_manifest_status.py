

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResultManifestStatus(enum.StrEnum):
    FINISHED = "finished"
    FAILED = "failed"

    def visit(self, finished: typing.Callable[[], T_Result], failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is ResultManifestStatus.FINISHED:
            return finished()
        if self is ResultManifestStatus.FAILED:
            return failed()
