

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_sciencelit_article_data import NlpSciencelitArticleData


class NlpSciencelitRetrievalSearchResultDebugInfo(UniversalBaseModel):
    """
    Returned by Delver API in SearchResult.debug_info.
    """

    article_data: typing_extensions.Annotated[
        typing.Optional[NlpSciencelitArticleData],
        FieldMetadata(alias="articleData"),
        pydantic.Field(
            alias="articleData", description="Only set if RequestOptions.debug_return_article_data is true."
        ),
    ] = None
    """
    Only set if RequestOptions.debug_return_article_data is true.
    """

    gold_docid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="goldDocid"), pydantic.Field(alias="goldDocid")
    ] = None
    gold_snippets: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="goldSnippets"), pydantic.Field(alias="goldSnippets")
    ] = None
    is_gold: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isGold"),
        pydantic.Field(alias="isGold", description="Not set by server; only used by evals."),
    ] = None
    """
    Not set by server; only used by evals.
    """

    reranking_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="rerankingScore"),
        pydantic.Field(alias="rerankingScore", description="See SearchResultInternal.reranking_score."),
    ] = None
    """
    See SearchResultInternal.reranking_score.
    """

    reverse_reranking_order: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="reverseRerankingOrder"),
        pydantic.Field(alias="reverseRerankingOrder", description="See SearchResultInternal.reverse_reranking_order."),
    ] = None
    """
    See SearchResultInternal.reverse_reranking_order.
    """

    section_ir_score: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, float]],
        FieldMetadata(alias="sectionIrScore"),
        pydantic.Field(alias="sectionIrScore", description="See SearchResultInternal.section_ir_score."),
    ] = None
    """
    See SearchResultInternal.section_ir_score.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSciencelitRetrievalSearchResultDebugInfo)
