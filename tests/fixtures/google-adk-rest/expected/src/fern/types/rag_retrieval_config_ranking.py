

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rag_retrieval_config_ranking_llm_ranker import RagRetrievalConfigRankingLlmRanker
from .rag_retrieval_config_ranking_rank_service import RagRetrievalConfigRankingRankService


class RagRetrievalConfigRanking(UniversalBaseModel):
    """
    Config for ranking and reranking.

    This data type is not supported in Gemini API.
    """

    llm_ranker: typing_extensions.Annotated[
        typing.Optional[RagRetrievalConfigRankingLlmRanker],
        FieldMetadata(alias="llmRanker"),
        pydantic.Field(alias="llmRanker", description="Optional. Config for LlmRanker."),
    ] = None
    """
    Optional. Config for LlmRanker.
    """

    rank_service: typing_extensions.Annotated[
        typing.Optional[RagRetrievalConfigRankingRankService],
        FieldMetadata(alias="rankService"),
        pydantic.Field(alias="rankService", description="Optional. Config for Rank Service."),
    ] = None
    """
    Optional. Config for Rank Service.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
