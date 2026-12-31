

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AzureVolumeTypes(enum.StrEnum):
    P4 = "P4"
    P6 = "P6"
    P10 = "P10"
    P15 = "P15"
    P20 = "P20"
    P30 = "P30"
    P40 = "P40"
    P50 = "P50"
    P60 = "P60"
    P70 = "P70"

    def visit(
        self,
        p4: typing.Callable[[], T_Result],
        p6: typing.Callable[[], T_Result],
        p10: typing.Callable[[], T_Result],
        p15: typing.Callable[[], T_Result],
        p20: typing.Callable[[], T_Result],
        p30: typing.Callable[[], T_Result],
        p40: typing.Callable[[], T_Result],
        p50: typing.Callable[[], T_Result],
        p60: typing.Callable[[], T_Result],
        p70: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AzureVolumeTypes.P4:
            return p4()
        if self is AzureVolumeTypes.P6:
            return p6()
        if self is AzureVolumeTypes.P10:
            return p10()
        if self is AzureVolumeTypes.P15:
            return p15()
        if self is AzureVolumeTypes.P20:
            return p20()
        if self is AzureVolumeTypes.P30:
            return p30()
        if self is AzureVolumeTypes.P40:
            return p40()
        if self is AzureVolumeTypes.P50:
            return p50()
        if self is AzureVolumeTypes.P60:
            return p60()
        if self is AzureVolumeTypes.P70:
            return p70()
