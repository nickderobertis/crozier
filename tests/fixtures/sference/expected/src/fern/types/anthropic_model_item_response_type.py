

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AnthropicModelItemResponseType(enum.StrEnum):
    MODEL = "model"

    def visit(self, model: typing.Callable[[], T_Result]) -> T_Result:
        if self is AnthropicModelItemResponseType.MODEL:
            return model()
