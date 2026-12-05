

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateChatCompletionResponseServiceTier(enum.StrEnum):
    """
    The service tier used for processing the request.
    """

    SCALE = "scale"
    DEFAULT = "default"

    def visit(self, scale: typing.Callable[[], T_Result], default: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateChatCompletionResponseServiceTier.SCALE:
            return scale()
        if self is CreateChatCompletionResponseServiceTier.DEFAULT:
            return default()
