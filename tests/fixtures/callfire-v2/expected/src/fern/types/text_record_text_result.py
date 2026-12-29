

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TextRecordTextResult(enum.StrEnum):
    """
    Result of a text (SENT, RECEIVED, DNT, TOO_BIG, INTERNAL_ERROR, CARRIER_ERROR, CARRIER_TEMP_ERROR, UNDIALED). See [call states and results](https://developers.callfire.com/results-responses-errors.html)
    """

    SENT = "SENT"
    RECEIVED = "RECEIVED"
    DNT = "DNT"
    TOO_BIG = "TOO_BIG"
    INTERNAL_ERROR = "INTERNAL_ERROR"
    CARRIER_ERROR = "CARRIER_ERROR"
    CARRIER_TEMP_ERROR = "CARRIER_TEMP_ERROR"
    UNDIALED = "UNDIALED"
    INVALID_NUMBER = "INVALID_NUMBER"

    def visit(
        self,
        sent: typing.Callable[[], T_Result],
        received: typing.Callable[[], T_Result],
        dnt: typing.Callable[[], T_Result],
        too_big: typing.Callable[[], T_Result],
        internal_error: typing.Callable[[], T_Result],
        carrier_error: typing.Callable[[], T_Result],
        carrier_temp_error: typing.Callable[[], T_Result],
        undialed: typing.Callable[[], T_Result],
        invalid_number: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TextRecordTextResult.SENT:
            return sent()
        if self is TextRecordTextResult.RECEIVED:
            return received()
        if self is TextRecordTextResult.DNT:
            return dnt()
        if self is TextRecordTextResult.TOO_BIG:
            return too_big()
        if self is TextRecordTextResult.INTERNAL_ERROR:
            return internal_error()
        if self is TextRecordTextResult.CARRIER_ERROR:
            return carrier_error()
        if self is TextRecordTextResult.CARRIER_TEMP_ERROR:
            return carrier_temp_error()
        if self is TextRecordTextResult.UNDIALED:
            return undialed()
        if self is TextRecordTextResult.INVALID_NUMBER:
            return invalid_number()
