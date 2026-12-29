

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TextBroadcastBigMessageStrategy(enum.StrEnum):
    """
    If message length exceeds 160 characters, multiple messages will be sent, SEND_MULTIPLE strategy is chosen by default. Available values: SEND_MULTIPLE - send text as multiple messages, DO_NOT_SEND - do not send text if it exceeds 160 characters, TRIM - trims text message to 160 characters
    """

    SEND_MULTIPLE = "SEND_MULTIPLE"
    DO_NOT_SEND = "DO_NOT_SEND"
    TRIM = "TRIM"
    MMS = "MMS"

    def visit(
        self,
        send_multiple: typing.Callable[[], T_Result],
        do_not_send: typing.Callable[[], T_Result],
        trim: typing.Callable[[], T_Result],
        mms: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TextBroadcastBigMessageStrategy.SEND_MULTIPLE:
            return send_multiple()
        if self is TextBroadcastBigMessageStrategy.DO_NOT_SEND:
            return do_not_send()
        if self is TextBroadcastBigMessageStrategy.TRIM:
            return trim()
        if self is TextBroadcastBigMessageStrategy.MMS:
            return mms()
