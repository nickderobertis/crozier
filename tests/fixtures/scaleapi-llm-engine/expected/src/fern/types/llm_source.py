

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LlmSource(enum.StrEnum):
    HUGGING_FACE = "hugging_face"

    def visit(self, hugging_face: typing.Callable[[], T_Result]) -> T_Result:
        if self is LlmSource.HUGGING_FACE:
            return hugging_face()
