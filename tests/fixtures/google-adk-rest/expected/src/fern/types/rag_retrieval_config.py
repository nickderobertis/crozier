

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rag_retrieval_config_filter import RagRetrievalConfigFilter
from .rag_retrieval_config_hybrid_search import RagRetrievalConfigHybridSearch
from .rag_retrieval_config_ranking import RagRetrievalConfigRanking


class RagRetrievalConfig(UniversalBaseModel):
    """
    Specifies the context retrieval config.

    This data type is not supported in Gemini API.
    """

    filter: typing.Optional[RagRetrievalConfigFilter] = pydantic.Field(default=None)
    """
    Optional. Config for filters.
    """

    hybrid_search: typing_extensions.Annotated[
        typing.Optional[RagRetrievalConfigHybridSearch],
        FieldMetadata(alias="hybridSearch"),
        pydantic.Field(alias="hybridSearch", description="Optional. Config for Hybrid Search."),
    ] = None
    """
    Optional. Config for Hybrid Search.
    """

    ranking: typing.Optional[RagRetrievalConfigRanking] = pydantic.Field(default=None)
    """
    Optional. Config for ranking and reranking.
    """

    top_k: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="topK"),
        pydantic.Field(alias="topK", description="Optional. The number of contexts to retrieve."),
    ] = None
    """
    Optional. The number of contexts to retrieve.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
