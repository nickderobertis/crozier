

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .fatcat_compact_doc_classification import FatcatCompactDocClassification
from .quality_salient_terms_salient_term_set import QualitySalientTermsSalientTermSet
from .repository_webref_webref_entity import RepositoryWebrefWebrefEntity
from .research_science_search_navboost_query_info import ResearchScienceSearchNavboostQueryInfo
from .research_science_search_source_url_docjoin_info_data_source import (
    ResearchScienceSearchSourceUrlDocjoinInfoDataSource,
)
from .research_science_search_source_url_docjoin_info_webref_entity_info import (
    ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfo,
)
from .science_index_signal import ScienceIndexSignal


class ResearchScienceSearchSourceUrlDocjoinInfo(UniversalBaseModel):
    """
    The proto containing all the information we extracted from docjoin, for the source_url of the dataset. NEXT TAG: 17
    """

    data_source: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchSourceUrlDocjoinInfoDataSource],
        FieldMetadata(alias="dataSource"),
        pydantic.Field(alias="dataSource"),
    ] = None
    display_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayUrl"),
        pydantic.Field(alias="displayUrl", description="The url used to display in the google search results. "),
    ] = None
    """
    The url used to display in the google search results. 
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The docid of the document. 
    """

    index_tier: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="indexTier"),
        pydantic.Field(
            alias="indexTier",
            description="Index tiers (BASE, UNIFIED_ZEPPELIN, etc) that the document belongs to. NOTE: Each document may belong to multiple tiers. NOTE: The original data type is an enum CompositeDoc::SubIndexType. However we don't want to depend on segindexer/compositedoc.proto because the proto is too large. Instead, we use CompositeDoc::SubIndexType_Name( subindexid) to convert into a string representation. To convert string back to CompositeDoc::SubIndexType, use CompositeDoc::SubIndexType_Parse.",
        ),
    ] = None
    """
    Index tiers (BASE, UNIFIED_ZEPPELIN, etc) that the document belongs to. NOTE: Each document may belong to multiple tiers. NOTE: The original data type is an enum CompositeDoc::SubIndexType. However we don't want to depend on segindexer/compositedoc.proto because the proto is too large. Instead, we use CompositeDoc::SubIndexType_Name( subindexid) to convert into a string representation. To convert string back to CompositeDoc::SubIndexType, use CompositeDoc::SubIndexType_Parse.
    """

    language_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="languageCode"),
        pydantic.Field(
            alias="languageCode",
            description="The language of the document in the string representation of LanguageCode. Converts from Language Enum to LanguageCode through i18n/identifiers/langenclanguagecodeconverter.h Please use i18n/identifiers/languagecodeconverter.h for converting between LanguageCode and string representation.",
        ),
    ] = None
    """
    The language of the document in the string representation of LanguageCode. Converts from Language Enum to LanguageCode through i18n/identifiers/langenclanguagecodeconverter.h Please use i18n/identifiers/languagecodeconverter.h for converting between LanguageCode and string representation.
    """

    latest_page_update_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="latestPageUpdateDate"),
        pydantic.Field(
            alias="latestPageUpdateDate",
            description="The syntactic date of a dataset document that reflects the publication date of the content.",
        ),
    ] = None
    """
    The syntactic date of a dataset document that reflects the publication date of the content.
    """

    navboost_query: typing_extensions.Annotated[
        typing.Optional[typing.List[ResearchScienceSearchNavboostQueryInfo]],
        FieldMetadata(alias="navboostQuery"),
        pydantic.Field(alias="navboostQuery", description="A sequence of Navboost queries for the dataset source_url."),
    ] = None
    """
    A sequence of Navboost queries for the dataset source_url.
    """

    pagerank: typing.Optional[int] = pydantic.Field(default=None)
    """
    The page rank of the document. 
    """

    petacat_info: typing_extensions.Annotated[
        typing.Optional[FatcatCompactDocClassification],
        FieldMetadata(alias="petacatInfo"),
        pydantic.Field(
            alias="petacatInfo",
            description="Petacat classifications for the web document. Normally the results from calling Petacat come in a PetacatResponse, which is very flexible and extensible. This proto takes most of the flexibility away - only rephil clusters, taxonomic classifications, and binary classifications, with discretized weights.",
        ),
    ] = None
    """
    Petacat classifications for the web document. Normally the results from calling Petacat come in a PetacatResponse, which is very flexible and extensible. This proto takes most of the flexibility away - only rephil clusters, taxonomic classifications, and binary classifications, with discretized weights.
    """

    salient_terms: typing_extensions.Annotated[
        typing.Optional[QualitySalientTermsSalientTermSet],
        FieldMetadata(alias="salientTerms"),
        pydantic.Field(
            alias="salientTerms",
            description="A set of salient terms extracted fromthe document. DEPRECATEAD. Moved to DatasetMetadata for performance reasons.",
        ),
    ] = None
    """
    A set of salient terms extracted fromthe document. DEPRECATEAD. Moved to DatasetMetadata for performance reasons.
    """

    scholar_info: typing_extensions.Annotated[
        typing.Optional[ScienceIndexSignal],
        FieldMetadata(alias="scholarInfo"),
        pydantic.Field(alias="scholarInfo", description="Science per-doc data for inclusion in websearch. "),
    ] = None
    """
    Science per-doc data for inclusion in websearch. 
    """

    spore_graph_mid: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="sporeGraphMid"),
        pydantic.Field(
            alias="sporeGraphMid", description="A set of entities from WebRef annotations that are in SPORE_GRAPH."
        ),
    ] = None
    """
    A set of entities from WebRef annotations that are in SPORE_GRAPH.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the document. 
    """

    top_entity: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefWebrefEntity]],
        FieldMetadata(alias="topEntity"),
        pydantic.Field(
            alias="topEntity",
            description="A set of top entities from WebrefAnnotation, top is defined by topicality score, see go/topicality-score for detail. DEPRECATED. See label_to_mids_map instead.",
        ),
    ] = None
    """
    A set of top entities from WebrefAnnotation, top is defined by topicality score, see go/topicality-score for detail. DEPRECATED. See label_to_mids_map instead.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url of the document. 
    """

    webref_entity: typing_extensions.Annotated[
        typing.Optional[typing.List[ResearchScienceSearchSourceUrlDocjoinInfoWebrefEntityInfo]],
        FieldMetadata(alias="webrefEntity"),
        pydantic.Field(alias="webrefEntity", description="A set of entities copied from WebRefEntities on cDoc."),
    ] = None
    """
    A set of entities copied from WebRefEntities on cDoc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ResearchScienceSearchSourceUrlDocjoinInfo)
