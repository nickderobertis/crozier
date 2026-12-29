

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InferenceBindingsBindingsItemGrantsItemRouteApi(enum.StrEnum):
    CHAT_COMPLETIONS = "chat-completions"
    RESPONSES = "responses"
    NATIVE = "native"

    def visit(
        self,
        chat_completions: typing.Callable[[], T_Result],
        responses: typing.Callable[[], T_Result],
        native: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InferenceBindingsBindingsItemGrantsItemRouteApi.CHAT_COMPLETIONS:
            return chat_completions()
        if self is InferenceBindingsBindingsItemGrantsItemRouteApi.RESPONSES:
            return responses()
        if self is InferenceBindingsBindingsItemGrantsItemRouteApi.NATIVE:
            return native()
