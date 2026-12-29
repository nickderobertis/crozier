

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SparseModelType(enum.StrEnum):
    """
    Enum for sparse model types supported in LlamaCloud.

    SPLADE: Uses HuggingFace Splade model for sparse embeddings
    BM25: Uses Qdrant's FastEmbed BM25 model for sparse embeddings
    AUTO: Automatically selects based on deployment mode (BYOC uses term frequency, Cloud uses Splade)
    """

    SPLADE = "splade"
    BM25 = "bm25"
    AUTO = "auto"

    def visit(
        self,
        splade: typing.Callable[[], T_Result],
        bm25: typing.Callable[[], T_Result],
        auto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SparseModelType.SPLADE:
            return splade()
        if self is SparseModelType.BM25:
            return bm25()
        if self is SparseModelType.AUTO:
            return auto()
