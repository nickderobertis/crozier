

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RealtimeResponseStatusDetailsReason(enum.StrEnum):
    """
    The reason the Response did not complete. For a `cancelled` Response,
    one of `turn_detected` (the server VAD detected a new start of speech)
    or `client_cancelled` (the client sent a cancel event). For an
    `incomplete` Response, one of `max_output_tokens` or `content_filter`
    (the server-side safety filter activated and cut off the response).
    """

    TURN_DETECTED = "turn_detected"
    CLIENT_CANCELLED = "client_cancelled"
    MAX_OUTPUT_TOKENS = "max_output_tokens"
    CONTENT_FILTER = "content_filter"

    def visit(
        self,
        turn_detected: typing.Callable[[], T_Result],
        client_cancelled: typing.Callable[[], T_Result],
        max_output_tokens: typing.Callable[[], T_Result],
        content_filter: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RealtimeResponseStatusDetailsReason.TURN_DETECTED:
            return turn_detected()
        if self is RealtimeResponseStatusDetailsReason.CLIENT_CANCELLED:
            return client_cancelled()
        if self is RealtimeResponseStatusDetailsReason.MAX_OUTPUT_TOKENS:
            return max_output_tokens()
        if self is RealtimeResponseStatusDetailsReason.CONTENT_FILTER:
            return content_filter()
