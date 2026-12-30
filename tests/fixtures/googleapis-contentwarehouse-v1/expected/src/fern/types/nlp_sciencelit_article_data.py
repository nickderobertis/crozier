

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_sciencelit_article_id import NlpSciencelitArticleId
from .nlp_sciencelit_article_metadata import NlpSciencelitArticleMetadata
from .nlp_sciencelit_citation_data import NlpSciencelitCitationData
from .nlp_sciencelit_pub_date import NlpSciencelitPubDate
from .nlp_sciencelit_referenced_block import NlpSciencelitReferencedBlock
from .nlx_data_schema_scale_set import NlxDataSchemaScaleSet
from .science_citation import ScienceCitation
from .science_index_signal import ScienceIndexSignal


class NlpSciencelitArticleData(UniversalBaseModel):
    """
    A copy of the text of an article along with references to internal figures and external citations, datasets, etc. Next available ID: 19
    """

    analyzed_text: typing_extensions.Annotated[
        typing.Optional[NlxDataSchemaScaleSet],
        FieldMetadata(alias="analyzedText"),
        pydantic.Field(
            alias="analyzedText",
            description="All the text in this article, separated into Sections and Paragraphs. See nlp_sciencelit.ScaleSetExtensions for the extensions to ScaleSet used.",
        ),
    ] = None
    """
    All the text in this article, separated into Sections and Paragraphs. See nlp_sciencelit.ScaleSetExtensions for the extensions to ScaleSet used.
    """

    article_id: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSciencelitArticleId]],
        FieldMetadata(alias="articleId"),
        pydantic.Field(alias="articleId"),
    ] = None
    citation: typing.Optional[typing.List[NlpSciencelitCitationData]] = pydantic.Field(default=None)
    """
    All references from this article (Bibliography).
    """

    earliest_pub_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="earliestPubDate"),
        pydantic.Field(
            alias="earliestPubDate",
            description="The result of selecting the earliest date from various metadata (PMC, PubMed Metadata, scholar citations).",
        ),
    ] = None
    """
    The result of selecting the earliest date from various metadata (PMC, PubMed Metadata, scholar citations).
    """

    metadata: typing.Optional[NlpSciencelitArticleMetadata] = None
    non_abstract_word_count: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nonAbstractWordCount"), pydantic.Field(alias="nonAbstractWordCount")
    ] = None
    parsed_from: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="parsedFrom"),
        pydantic.Field(alias="parsedFrom", description="Path of the source document from which this was parsed."),
    ] = None
    """
    Path of the source document from which this was parsed.
    """

    pub_date: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSciencelitPubDate]],
        FieldMetadata(alias="pubDate"),
        pydantic.Field(alias="pubDate", description="All dates from the PMC article metadata Year/Mon/Day."),
    ] = None
    """
    All dates from the PMC article metadata Year/Mon/Day.
    """

    referenced_block: typing_extensions.Annotated[
        typing.Optional[typing.List[NlpSciencelitReferencedBlock]],
        FieldMetadata(alias="referencedBlock"),
        pydantic.Field(alias="referencedBlock", description="All figure captions within this article."),
    ] = None
    """
    All figure captions within this article.
    """

    scholar_citation: typing_extensions.Annotated[
        typing.Optional[ScienceCitation],
        FieldMetadata(alias="scholarCitation"),
        pydantic.Field(alias="scholarCitation", description="Citation for this article."),
    ] = None
    """
    Citation for this article.
    """

    scholar_document: typing_extensions.Annotated[
        typing.Optional[typing.List["CompositeDoc"]],
        FieldMetadata(alias="scholarDocument"),
        pydantic.Field(alias="scholarDocument", description="DocJoins with full text article."),
    ] = None
    """
    DocJoins with full text article.
    """

    scholar_signal: typing_extensions.Annotated[
        typing.Optional[ScienceIndexSignal],
        FieldMetadata(alias="scholarSignal"),
        pydantic.Field(alias="scholarSignal", description="May also add the Scholar index signal information:"),
    ] = None
    """
    May also add the Scholar index signal information:
    """

    source: typing.Optional[str] = pydantic.Field(default=None)
    """
    Source of this article data (e.g., PubMed, scholar index, other source.).
    """

    title: typing.Optional[str] = None
    word_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="wordCount"),
        pydantic.Field(
            alias="wordCount",
            description="Number of words in the entire article and everywhere outside of abstract sections.",
        ),
    ] = None
    """
    Number of words in the entire article and everywhere outside of abstract sections.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .composite_doc import CompositeDoc
from .composite_doc_live_experiment_info import CompositeDocLiveExperimentInfo
from .composite_doc_live_experiment_info_per_live_experiment_info import (
    CompositeDocLiveExperimentInfoPerLiveExperimentInfo,
)

update_forward_refs(
    NlpSciencelitArticleData,
    CompositeDoc=CompositeDoc,
    CompositeDocLiveExperimentInfo=CompositeDocLiveExperimentInfo,
    CompositeDocLiveExperimentInfoPerLiveExperimentInfo=CompositeDocLiveExperimentInfoPerLiveExperimentInfo,
)
