

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PythonVersion(enum.StrEnum):
    """
    An enumeration.
    """

    THREE9 = "3.9"
    THREE10 = "3.10"
    THREE11 = "3.11"
    THREE12 = "3.12"
    THREE13 = "3.13"

    def visit(
        self,
        three9: typing.Callable[[], T_Result],
        three10: typing.Callable[[], T_Result],
        three11: typing.Callable[[], T_Result],
        three12: typing.Callable[[], T_Result],
        three13: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PythonVersion.THREE9:
            return three9()
        if self is PythonVersion.THREE10:
            return three10()
        if self is PythonVersion.THREE11:
            return three11()
        if self is PythonVersion.THREE12:
            return three12()
        if self is PythonVersion.THREE13:
            return three13()
