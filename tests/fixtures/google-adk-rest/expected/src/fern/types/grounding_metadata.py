

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .grounding_chunk import GroundingChunk
from .grounding_metadata_source_flagging_uri import GroundingMetadataSourceFlaggingUri
from .grounding_support import GroundingSupport
from .retrieval_metadata import RetrievalMetadata
from .search_entry_point import SearchEntryPoint


class GroundingMetadata(UniversalBaseModel):
    """
    Information for various kinds of grounding.
    """

    image_search_queries: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="imageSearchQueries"),
        pydantic.Field(
            alias="imageSearchQueries",
            description="Optional. The image search queries that were used to generate the content. This field is populated only when the grounding source is Google Search with the Image Search search_type enabled.",
        ),
    ] = None
    """
    Optional. The image search queries that were used to generate the content. This field is populated only when the grounding source is Google Search with the Image Search search_type enabled.
    """

    grounding_chunks: typing_extensions.Annotated[
        typing.Optional[typing.List[GroundingChunk]],
        FieldMetadata(alias="groundingChunks"),
        pydantic.Field(
            alias="groundingChunks",
            description="A list of supporting references retrieved from the grounding\n      source. This field is populated when the grounding source is Google\n      Search, Vertex AI Search, or Google Maps.\n      ",
        ),
    ] = None
    """
    A list of supporting references retrieved from the grounding
          source. This field is populated when the grounding source is Google
          Search, Vertex AI Search, or Google Maps.
          
    """

    grounding_supports: typing_extensions.Annotated[
        typing.Optional[typing.List[GroundingSupport]],
        FieldMetadata(alias="groundingSupports"),
        pydantic.Field(alias="groundingSupports", description="List of grounding support."),
    ] = None
    """
    List of grounding support.
    """

    retrieval_metadata: typing_extensions.Annotated[
        typing.Optional[RetrievalMetadata],
        FieldMetadata(alias="retrievalMetadata"),
        pydantic.Field(alias="retrievalMetadata", description="Metadata related to retrieval in the grounding flow."),
    ] = None
    """
    Metadata related to retrieval in the grounding flow.
    """

    search_entry_point: typing_extensions.Annotated[
        typing.Optional[SearchEntryPoint],
        FieldMetadata(alias="searchEntryPoint"),
        pydantic.Field(
            alias="searchEntryPoint",
            description="Optional. Google search entry for the following-up web\n      searches.",
        ),
    ] = None
    """
    Optional. Google search entry for the following-up web
          searches.
    """

    web_search_queries: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="webSearchQueries"),
        pydantic.Field(alias="webSearchQueries", description="Web search queries for the following-up web search."),
    ] = None
    """
    Web search queries for the following-up web search.
    """

    google_maps_widget_context_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="googleMapsWidgetContextToken"),
        pydantic.Field(
            alias="googleMapsWidgetContextToken",
            description="Optional. Output only. Deprecated: The Google Maps contextual widget behavior in Grounding with Google Maps is being deprecated; this field is planned for removal and will no longer be populated once removed. A token that can be used to render a Google Maps widget with the contextual data. This field is populated only when the grounding source is Google Maps.",
        ),
    ] = None
    """
    Optional. Output only. Deprecated: The Google Maps contextual widget behavior in Grounding with Google Maps is being deprecated; this field is planned for removal and will no longer be populated once removed. A token that can be used to render a Google Maps widget with the contextual data. This field is populated only when the grounding source is Google Maps.
    """

    retrieval_queries: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="retrievalQueries"),
        pydantic.Field(
            alias="retrievalQueries",
            description="Optional. The queries that were executed by the retrieval tools. This field is populated only when the grounding source is a retrieval tool, such as Vertex AI Search. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Optional. The queries that were executed by the retrieval tools. This field is populated only when the grounding source is a retrieval tool, such as Vertex AI Search. This field is not supported in Gemini API.
    """

    source_flagging_uris: typing_extensions.Annotated[
        typing.Optional[typing.List[GroundingMetadataSourceFlaggingUri]],
        FieldMetadata(alias="sourceFlaggingUris"),
        pydantic.Field(
            alias="sourceFlaggingUris",
            description="Optional. Output only. A list of URIs that can be used to flag a place or review for inappropriate content. This field is populated only when the grounding source is Google Maps. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Optional. Output only. A list of URIs that can be used to flag a place or review for inappropriate content. This field is populated only when the grounding source is Google Maps. This field is not supported in Gemini API.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
