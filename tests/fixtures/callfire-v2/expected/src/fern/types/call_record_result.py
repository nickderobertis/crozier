

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CallRecordResult(enum.StrEnum):
    """
    ~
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
        if self is CallRecordResult.LA:
            return la()
        if self is CallRecordResult.AM:
            return am()
        if self is CallRecordResult.BUSY:
            return busy()
        if self is CallRecordResult.DNC:
            return dnc()
        if self is CallRecordResult.XFER:
            return xfer()
        if self is CallRecordResult.NO_ANS:
            return no_ans()
        if self is CallRecordResult.XFER_LEG:
            return xfer_leg()
        if self is CallRecordResult.INTERNAL_ERROR:
            return internal_error()
        if self is CallRecordResult.CARRIER_ERROR:
            return carrier_error()
        if self is CallRecordResult.CARRIER_TEMP_ERROR:
            return carrier_temp_error()
        if self is CallRecordResult.UNDIALED:
            return undialed()
        if self is CallRecordResult.SD:
            return sd()
        if self is CallRecordResult.POSTPONED:
            return postponed()
        if self is CallRecordResult.ABANDONED:
            return abandoned()
        if self is CallRecordResult.SKIPPED:
            return skipped()
