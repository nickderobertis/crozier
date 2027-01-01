

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SystemMessageInfoType(enum.StrEnum):
    WARN = "WARN"
    BLOCK = "BLOCK"

    def visit(self, warn: typing.Callable[[], T_Result], block: typing.Callable[[], T_Result]) -> T_Result:
        if self is SystemMessageInfoType.WARN:
            return warn()
        if self is SystemMessageInfoType.BLOCK:
            return block()
