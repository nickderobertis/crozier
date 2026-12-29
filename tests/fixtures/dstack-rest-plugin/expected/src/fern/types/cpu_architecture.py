

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CpuArchitecture(enum.StrEnum):
    """
    An enumeration.
    """

    X86 = "x86"
    ARM = "arm"

    def visit(self, x86: typing.Callable[[], T_Result], arm: typing.Callable[[], T_Result]) -> T_Result:
        if self is CpuArchitecture.X86:
            return x86()
        if self is CpuArchitecture.ARM:
            return arm()
