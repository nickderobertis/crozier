

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunReleaseResponseStage(enum.StrEnum):
    RELEASED = "released"

    def visit(self, released: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunReleaseResponseStage.RELEASED:
            return released()
