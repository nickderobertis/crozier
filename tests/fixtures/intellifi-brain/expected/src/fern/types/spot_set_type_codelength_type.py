

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotSetTypeCodelengthType(enum.StrEnum):
    """
    Spot set type `codelength`; Matches all Item codes that have the exact same length in bits as specified by this value
    """

    CODELENGTH = "codelength"

    def visit(self, codelength: typing.Callable[[], T_Result]) -> T_Result:
        if self is SpotSetTypeCodelengthType.CODELENGTH:
            return codelength()
