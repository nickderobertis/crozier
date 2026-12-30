

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InstrumentRecordRole(enum.StrEnum):
    GENERATOR = "generator"
    RECEIVER = "receiver"
    ATTENUATOR = "attenuator"
    SUPPLY = "supply"
    OTHER = "other"

    def visit(
        self,
        generator: typing.Callable[[], T_Result],
        receiver: typing.Callable[[], T_Result],
        attenuator: typing.Callable[[], T_Result],
        supply: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InstrumentRecordRole.GENERATOR:
            return generator()
        if self is InstrumentRecordRole.RECEIVER:
            return receiver()
        if self is InstrumentRecordRole.ATTENUATOR:
            return attenuator()
        if self is InstrumentRecordRole.SUPPLY:
            return supply()
        if self is InstrumentRecordRole.OTHER:
            return other()
