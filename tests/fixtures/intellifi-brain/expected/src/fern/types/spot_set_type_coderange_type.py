

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotSetTypeCoderangeType(enum.StrEnum):
    """
    Spot set type `coderange`; Matches all Items codes if within specified range as specified by this set
    """

    CODERANGE = "coderange"

    def visit(self, coderange: typing.Callable[[], T_Result]) -> T_Result:
        if self is SpotSetTypeCoderangeType.CODERANGE:
            return coderange()
