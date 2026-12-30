

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FundingSourceChannelsItem(enum.StrEnum):
    ACH = "ach"
    REAL_TIME_PAYMENTS = "real-time-payments"
    WIRE = "wire"
    EXTERNAL = "external"

    def visit(
        self,
        ach: typing.Callable[[], T_Result],
        real_time_payments: typing.Callable[[], T_Result],
        wire: typing.Callable[[], T_Result],
        external: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FundingSourceChannelsItem.ACH:
            return ach()
        if self is FundingSourceChannelsItem.REAL_TIME_PAYMENTS:
            return real_time_payments()
        if self is FundingSourceChannelsItem.WIRE:
            return wire()
        if self is FundingSourceChannelsItem.EXTERNAL:
            return external()
