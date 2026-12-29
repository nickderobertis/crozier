

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventSessionRetryAttemptPropertiesScope(enum.StrEnum):
    REQUEST = "request"
    LIVE_STEP = "live-step"
    MAX_CANDIDATE = "max-candidate"
    MAX_JUDGE = "max-judge"

    def visit(
        self,
        request: typing.Callable[[], T_Result],
        live_step: typing.Callable[[], T_Result],
        max_candidate: typing.Callable[[], T_Result],
        max_judge: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventSessionRetryAttemptPropertiesScope.REQUEST:
            return request()
        if self is EventSessionRetryAttemptPropertiesScope.LIVE_STEP:
            return live_step()
        if self is EventSessionRetryAttemptPropertiesScope.MAX_CANDIDATE:
            return max_candidate()
        if self is EventSessionRetryAttemptPropertiesScope.MAX_JUDGE:
            return max_judge()
