

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomSimilaritySettingsEmbeddingModel(enum.StrEnum):
    OPENAI_TEXT_EMBEDDING3SMALL = "openai/text-embedding-3-small"
    AZURE_TEXT_EMBEDDING_ADA002 = "azure/text-embedding-ada-002"

    def visit(
        self,
        openai_text_embedding3small: typing.Callable[[], T_Result],
        azure_text_embedding_ada002: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CustomSimilaritySettingsEmbeddingModel.OPENAI_TEXT_EMBEDDING3SMALL:
            return openai_text_embedding3small()
        if self is CustomSimilaritySettingsEmbeddingModel.AZURE_TEXT_EMBEDDING_ADA002:
            return azure_text_embedding_ada002()
