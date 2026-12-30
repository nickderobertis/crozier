

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunInferenceReviewNamedGrantRouteApi(enum.StrEnum):
    CHAT_COMPLETIONS = "chat-completions"
    RESPONSES = "responses"
    NATIVE = "native"

    def visit(
        self,
        chat_completions: typing.Callable[[], T_Result],
        responses: typing.Callable[[], T_Result],
        native: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RunInferenceReviewNamedGrantRouteApi.CHAT_COMPLETIONS:
            return chat_completions()
        if self is RunInferenceReviewNamedGrantRouteApi.RESPONSES:
            return responses()
        if self is RunInferenceReviewNamedGrantRouteApi.NATIVE:
            return native()
