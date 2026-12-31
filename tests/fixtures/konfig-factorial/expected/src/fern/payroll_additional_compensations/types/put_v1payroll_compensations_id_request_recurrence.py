

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1PayrollCompensationsIdRequestRecurrence(enum.StrEnum):
    MONTHLY = "monthly"
    EVERY2MONTHS = "every_2_months"
    EVERY3MONTHS = "every_3_months"
    EVERY4MONTHS = "every_4_months"
    EVERY5MONTHS = "every_5_months"
    EVERY6MONTHS = "every_6_months"
    EVERY7MONTHS = "every_7_months"
    EVERY8MONTHS = "every_8_months"
    EVERY9MONTHS = "every_9_months"
    EVERY10MONTHS = "every_10_months"
    EVERY11MONTHS = "every_11_months"
    EVERY12MONTHS = "every_12_months"

    def visit(
        self,
        monthly: typing.Callable[[], T_Result],
        every2months: typing.Callable[[], T_Result],
        every3months: typing.Callable[[], T_Result],
        every4months: typing.Callable[[], T_Result],
        every5months: typing.Callable[[], T_Result],
        every6months: typing.Callable[[], T_Result],
        every7months: typing.Callable[[], T_Result],
        every8months: typing.Callable[[], T_Result],
        every9months: typing.Callable[[], T_Result],
        every10months: typing.Callable[[], T_Result],
        every11months: typing.Callable[[], T_Result],
        every12months: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutV1PayrollCompensationsIdRequestRecurrence.MONTHLY:
            return monthly()
        if self is PutV1PayrollCompensationsIdRequestRecurrence.EVERY2MONTHS:
            return every2months()
        if self is PutV1PayrollCompensationsIdRequestRecurrence.EVERY3MONTHS:
            return every3months()
        if self is PutV1PayrollCompensationsIdRequestRecurrence.EVERY4MONTHS:
            return every4months()
        if self is PutV1PayrollCompensationsIdRequestRecurrence.EVERY5MONTHS:
            return every5months()
        if self is PutV1PayrollCompensationsIdRequestRecurrence.EVERY6MONTHS:
            return every6months()
        if self is PutV1PayrollCompensationsIdRequestRecurrence.EVERY7MONTHS:
            return every7months()
        if self is PutV1PayrollCompensationsIdRequestRecurrence.EVERY8MONTHS:
            return every8months()
        if self is PutV1PayrollCompensationsIdRequestRecurrence.EVERY9MONTHS:
            return every9months()
        if self is PutV1PayrollCompensationsIdRequestRecurrence.EVERY10MONTHS:
            return every10months()
        if self is PutV1PayrollCompensationsIdRequestRecurrence.EVERY11MONTHS:
            return every11months()
        if self is PutV1PayrollCompensationsIdRequestRecurrence.EVERY12MONTHS:
            return every12months()
