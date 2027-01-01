

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AtsAnalyzeResponseDataAiStatus(enum.StrEnum):
    """
    `unavailable` means no model could be routed for this request — a server-side
    configuration problem, not a bad request. The deterministic report is still returned,
    `ai` is null, no credits are charged, and the scan quota unit is refunded, so
    `quota` reflects the balance after the refund.
    """

    OK = "ok"
    UNAVAILABLE = "unavailable"

    def visit(self, ok: typing.Callable[[], T_Result], unavailable: typing.Callable[[], T_Result]) -> T_Result:
        if self is AtsAnalyzeResponseDataAiStatus.OK:
            return ok()
        if self is AtsAnalyzeResponseDataAiStatus.UNAVAILABLE:
            return unavailable()
