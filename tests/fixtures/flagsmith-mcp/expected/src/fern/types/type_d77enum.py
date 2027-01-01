

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TypeD77Enum(enum.StrEnum):
    """
    * `STANDARD` - STANDARD
    * `MULTIVARIATE` - MULTIVARIATE
    """

    STANDARD = "STANDARD"
    MULTIVARIATE = "MULTIVARIATE"

    def visit(self, standard: typing.Callable[[], T_Result], multivariate: typing.Callable[[], T_Result]) -> T_Result:
        if self is TypeD77Enum.STANDARD:
            return standard()
        if self is TypeD77Enum.MULTIVARIATE:
            return multivariate()
