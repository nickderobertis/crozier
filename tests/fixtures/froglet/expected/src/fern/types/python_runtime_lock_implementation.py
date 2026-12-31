

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PythonRuntimeLockImplementation(enum.StrEnum):
    CPYTHON = "cpython"

    def visit(self, cpython: typing.Callable[[], T_Result]) -> T_Result:
        if self is PythonRuntimeLockImplementation.CPYTHON:
            return cpython()
