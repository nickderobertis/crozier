

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V3StorageType(enum.StrEnum):
    GP3 = "GP3"
    IO2 = "IO2"

    def visit(self, gp3: typing.Callable[[], T_Result], io2: typing.Callable[[], T_Result]) -> T_Result:
        if self is V3StorageType.GP3:
            return gp3()
        if self is V3StorageType.IO2:
            return io2()
