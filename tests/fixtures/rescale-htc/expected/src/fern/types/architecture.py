

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Architecture(enum.StrEnum):
    AARCH64 = "AARCH64"
    X86 = "X86"
    A100 = "A100"

    def visit(
        self,
        aarch64: typing.Callable[[], T_Result],
        x86: typing.Callable[[], T_Result],
        a100: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Architecture.AARCH64:
            return aarch64()
        if self is Architecture.X86:
            return x86()
        if self is Architecture.A100:
            return a100()
