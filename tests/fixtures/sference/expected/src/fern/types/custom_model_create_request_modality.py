

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomModelCreateRequestModality(enum.StrEnum):
    TEXT_GENERATION = "text_generation"
    TEXT_EMBEDDING = "text_embedding"

    def visit(
        self, text_generation: typing.Callable[[], T_Result], text_embedding: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is CustomModelCreateRequestModality.TEXT_GENERATION:
            return text_generation()
        if self is CustomModelCreateRequestModality.TEXT_EMBEDDING:
            return text_embedding()
