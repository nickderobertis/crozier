

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreWeightProtoUnit(enum.StrEnum):
    UNIT_UNKNOWN = "UNIT_UNKNOWN"
    METRIC_TON = "METRIC_TON"
    LONG_TON = "LONG_TON"
    SHORT_TON = "SHORT_TON"
    POUND = "POUND"
    KILOGRAM = "KILOGRAM"

    def visit(
        self,
        unit_unknown: typing.Callable[[], T_Result],
        metric_ton: typing.Callable[[], T_Result],
        long_ton: typing.Callable[[], T_Result],
        short_ton: typing.Callable[[], T_Result],
        pound: typing.Callable[[], T_Result],
        kilogram: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreWeightProtoUnit.UNIT_UNKNOWN:
            return unit_unknown()
        if self is GeostoreWeightProtoUnit.METRIC_TON:
            return metric_ton()
        if self is GeostoreWeightProtoUnit.LONG_TON:
            return long_ton()
        if self is GeostoreWeightProtoUnit.SHORT_TON:
            return short_ton()
        if self is GeostoreWeightProtoUnit.POUND:
            return pound()
        if self is GeostoreWeightProtoUnit.KILOGRAM:
            return kilogram()
