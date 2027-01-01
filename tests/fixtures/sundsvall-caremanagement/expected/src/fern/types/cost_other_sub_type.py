

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CostOtherSubType(enum.StrEnum):
    """
    Sub type when the cost type is OTHER
    """

    OTHER = "OTHER"
    MUNICIPAL_FEES = "MUNICIPAL_FEES"
    ACUTE_DENTAL = "ACUTE_DENTAL"

    def visit(
        self,
        other: typing.Callable[[], T_Result],
        municipal_fees: typing.Callable[[], T_Result],
        acute_dental: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CostOtherSubType.OTHER:
            return other()
        if self is CostOtherSubType.MUNICIPAL_FEES:
            return municipal_fees()
        if self is CostOtherSubType.ACUTE_DENTAL:
            return acute_dental()
