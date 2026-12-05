

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetarPhenomenonModifier(enum.StrEnum):
    PATCHES = "patches"
    BLOWING = "blowing"
    LOW_DRIFTING = "low_drifting"
    FREEZING = "freezing"
    SHALLOW = "shallow"
    PARTIAL = "partial"
    SHOWERS = "showers"

    def visit(
        self,
        patches: typing.Callable[[], T_Result],
        blowing: typing.Callable[[], T_Result],
        low_drifting: typing.Callable[[], T_Result],
        freezing: typing.Callable[[], T_Result],
        shallow: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        showers: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MetarPhenomenonModifier.PATCHES:
            return patches()
        if self is MetarPhenomenonModifier.BLOWING:
            return blowing()
        if self is MetarPhenomenonModifier.LOW_DRIFTING:
            return low_drifting()
        if self is MetarPhenomenonModifier.FREEZING:
            return freezing()
        if self is MetarPhenomenonModifier.SHALLOW:
            return shallow()
        if self is MetarPhenomenonModifier.PARTIAL:
            return partial()
        if self is MetarPhenomenonModifier.SHOWERS:
            return showers()
