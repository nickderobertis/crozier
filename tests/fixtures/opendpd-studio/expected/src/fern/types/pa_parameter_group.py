

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaParameterGroup(enum.StrEnum):
    GAIN = "gain"
    MEMORY = "memory"
    DYNAMICS = "dynamics"
    ARCHITECTURE = "architecture"

    def visit(
        self,
        gain: typing.Callable[[], T_Result],
        memory: typing.Callable[[], T_Result],
        dynamics: typing.Callable[[], T_Result],
        architecture: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PaParameterGroup.GAIN:
            return gain()
        if self is PaParameterGroup.MEMORY:
            return memory()
        if self is PaParameterGroup.DYNAMICS:
            return dynamics()
        if self is PaParameterGroup.ARCHITECTURE:
            return architecture()
