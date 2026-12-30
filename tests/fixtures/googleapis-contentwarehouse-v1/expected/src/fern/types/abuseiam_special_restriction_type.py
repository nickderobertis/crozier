

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamSpecialRestrictionType(enum.StrEnum):
    ALCOHOL = "ALCOHOL"

    def visit(self, alcohol: typing.Callable[[], T_Result]) -> T_Result:
        if self is AbuseiamSpecialRestrictionType.ALCOHOL:
            return alcohol()
