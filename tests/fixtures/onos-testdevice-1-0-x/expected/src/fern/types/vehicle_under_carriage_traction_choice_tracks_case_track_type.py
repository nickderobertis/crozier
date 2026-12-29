

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VehicleUnderCarriageTractionChoiceTracksCaseTrackType(enum.StrEnum):
    """
    Track material
    """

    RUBBER = "rubber"
    STEEL = "steel"

    def visit(self, rubber: typing.Callable[[], T_Result], steel: typing.Callable[[], T_Result]) -> T_Result:
        if self is VehicleUnderCarriageTractionChoiceTracksCaseTrackType.RUBBER:
            return rubber()
        if self is VehicleUnderCarriageTractionChoiceTracksCaseTrackType.STEEL:
            return steel()
