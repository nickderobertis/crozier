

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AccountReceiverPeriodTimeUnit(enum.StrEnum):
    """
    ~
    """

    NANOSECONDS = "NANOSECONDS"
    MICROSECONDS = "MICROSECONDS"
    MILLISECONDS = "MILLISECONDS"
    SECONDS = "SECONDS"
    MINUTES = "MINUTES"
    HOURS = "HOURS"
    DAYS = "DAYS"

    def visit(
        self,
        nanoseconds: typing.Callable[[], T_Result],
        microseconds: typing.Callable[[], T_Result],
        milliseconds: typing.Callable[[], T_Result],
        seconds: typing.Callable[[], T_Result],
        minutes: typing.Callable[[], T_Result],
        hours: typing.Callable[[], T_Result],
        days: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AccountReceiverPeriodTimeUnit.NANOSECONDS:
            return nanoseconds()
        if self is AccountReceiverPeriodTimeUnit.MICROSECONDS:
            return microseconds()
        if self is AccountReceiverPeriodTimeUnit.MILLISECONDS:
            return milliseconds()
        if self is AccountReceiverPeriodTimeUnit.SECONDS:
            return seconds()
        if self is AccountReceiverPeriodTimeUnit.MINUTES:
            return minutes()
        if self is AccountReceiverPeriodTimeUnit.HOURS:
            return hours()
        if self is AccountReceiverPeriodTimeUnit.DAYS:
            return days()
