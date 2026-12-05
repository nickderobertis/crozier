

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertUrgency(enum.StrEnum):
    IMMEDIATE = "Immediate"
    EXPECTED = "Expected"
    FUTURE = "Future"
    PAST = "Past"
    UNKNOWN = "Unknown"

    def visit(
        self,
        immediate: typing.Callable[[], T_Result],
        expected: typing.Callable[[], T_Result],
        future: typing.Callable[[], T_Result],
        past: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlertUrgency.IMMEDIATE:
            return immediate()
        if self is AlertUrgency.EXPECTED:
            return expected()
        if self is AlertUrgency.FUTURE:
            return future()
        if self is AlertUrgency.PAST:
            return past()
        if self is AlertUrgency.UNKNOWN:
            return unknown()
