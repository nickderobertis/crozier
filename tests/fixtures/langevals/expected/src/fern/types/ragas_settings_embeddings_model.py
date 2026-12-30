

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RagasSettingsEmbeddingsModel(enum.StrEnum):
    """
    The model to use for embeddings.
    """

    OPENAI_TEXT_EMBEDDING_ADA002 = "openai/text-embedding-ada-002"
    AZURE_TEXT_EMBEDDING_ADA002 = "azure/text-embedding-ada-002"

    def visit(
        self,
        openai_text_embedding_ada002: typing.Callable[[], T_Result],
        azure_text_embedding_ada002: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RagasSettingsEmbeddingsModel.OPENAI_TEXT_EMBEDDING_ADA002:
            return openai_text_embedding_ada002()
        if self is RagasSettingsEmbeddingsModel.AZURE_TEXT_EMBEDDING_ADA002:
            return azure_text_embedding_ada002()
