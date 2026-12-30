

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CallFinalCallResult(enum.StrEnum):
    """
    Result of a call (LA, AM, BUSY, DNC, XFER, NO_ANS, XFER_LEG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED, SD, POSTPONED, ABANDONED, SKIPPED). See [call states and results](https://developers.callfire.com/results-responses-errors.html)
    """

    LA = "LA"
    AM = "AM"
    BUSY = "BUSY"
    DNC = "DNC"
    XFER = "XFER"
    NO_ANS = "NO_ANS"
    XFER_LEG = "XFER_LEG"
    INTERNAL_ERROR = "INTERNAL_ERROR"
    CARRIER_ERROR = "CARRIER_ERROR"
    CARRIER_TEMP_ERROR = "CARRIER_TEMP_ERROR"
    UNDIALED = "UNDIALED"
    SD = "SD"
    POSTPONED = "POSTPONED"
    ABANDONED = "ABANDONED"
    SKIPPED = "SKIPPED"

    def visit(
        self,
        la: typing.Callable[[], T_Result],
        am: typing.Callable[[], T_Result],
        busy: typing.Callable[[], T_Result],
        dnc: typing.Callable[[], T_Result],
        xfer: typing.Callable[[], T_Result],
        no_ans: typing.Callable[[], T_Result],
        xfer_leg: typing.Callable[[], T_Result],
        internal_error: typing.Callable[[], T_Result],
        carrier_error: typing.Callable[[], T_Result],
        carrier_temp_error: typing.Callable[[], T_Result],
        undialed: typing.Callable[[], T_Result],
        sd: typing.Callable[[], T_Result],
        postponed: typing.Callable[[], T_Result],
        abandoned: typing.Callable[[], T_Result],
        skipped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CallFinalCallResult.LA:
            return la()
        if self is CallFinalCallResult.AM:
            return am()
        if self is CallFinalCallResult.BUSY:
            return busy()
        if self is CallFinalCallResult.DNC:
            return dnc()
        if self is CallFinalCallResult.XFER:
            return xfer()
        if self is CallFinalCallResult.NO_ANS:
            return no_ans()
        if self is CallFinalCallResult.XFER_LEG:
            return xfer_leg()
        if self is CallFinalCallResult.INTERNAL_ERROR:
            return internal_error()
        if self is CallFinalCallResult.CARRIER_ERROR:
            return carrier_error()
        if self is CallFinalCallResult.CARRIER_TEMP_ERROR:
            return carrier_temp_error()
        if self is CallFinalCallResult.UNDIALED:
            return undialed()
        if self is CallFinalCallResult.SD:
            return sd()
        if self is CallFinalCallResult.POSTPONED:
            return postponed()
        if self is CallFinalCallResult.ABANDONED:
            return abandoned()
        if self is CallFinalCallResult.SKIPPED:
            return skipped()
