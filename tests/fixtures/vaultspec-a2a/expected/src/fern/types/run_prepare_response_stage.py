

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunPrepareResponseStage(enum.StrEnum):
    PREPARED = "prepared"

    def visit(self, prepared: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunPrepareResponseStage.PREPARED:
            return prepared()
