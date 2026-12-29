

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ManagedOpenAiEmbeddingModelName(enum.StrEnum):
    """
    The name of the OpenAI embedding model.
    """

    OPENAI_TEXT_EMBEDDING3SMALL = "openai-text-embedding-3-small"

    def visit(self, openai_text_embedding3small: typing.Callable[[], T_Result]) -> T_Result:
        if self is ManagedOpenAiEmbeddingModelName.OPENAI_TEXT_EMBEDDING3SMALL:
            return openai_text_embedding3small()
