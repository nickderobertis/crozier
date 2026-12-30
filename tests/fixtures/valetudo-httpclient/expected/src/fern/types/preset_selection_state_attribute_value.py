

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PresetSelectionStateAttributeValue(enum.StrEnum):
    OFF = "off"
    MIN = "min"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    MAX = "max"
    TURBO = "turbo"
    CUSTOM = "custom"
    VACUUM = "vacuum"
    MOP = "mop"
    VACUUM_AND_MOP = "vacuum_and_mop"
    VACUUM_THEN_MOP = "vacuum_then_mop"

    def visit(
        self,
        off: typing.Callable[[], T_Result],
        min: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
        max: typing.Callable[[], T_Result],
        turbo: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
        vacuum: typing.Callable[[], T_Result],
        mop: typing.Callable[[], T_Result],
        vacuum_and_mop: typing.Callable[[], T_Result],
        vacuum_then_mop: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PresetSelectionStateAttributeValue.OFF:
            return off()
        if self is PresetSelectionStateAttributeValue.MIN:
            return min()
        if self is PresetSelectionStateAttributeValue.LOW:
            return low()
        if self is PresetSelectionStateAttributeValue.MEDIUM:
            return medium()
        if self is PresetSelectionStateAttributeValue.HIGH:
            return high()
        if self is PresetSelectionStateAttributeValue.MAX:
            return max()
        if self is PresetSelectionStateAttributeValue.TURBO:
            return turbo()
        if self is PresetSelectionStateAttributeValue.CUSTOM:
            return custom()
        if self is PresetSelectionStateAttributeValue.VACUUM:
            return vacuum()
        if self is PresetSelectionStateAttributeValue.MOP:
            return mop()
        if self is PresetSelectionStateAttributeValue.VACUUM_AND_MOP:
            return vacuum_and_mop()
        if self is PresetSelectionStateAttributeValue.VACUUM_THEN_MOP:
            return vacuum_then_mop()
