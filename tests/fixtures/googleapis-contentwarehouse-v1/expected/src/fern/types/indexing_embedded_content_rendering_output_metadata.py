

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_render_event import HtmlrenderWebkitHeadlessProtoRenderEvent
from .indexing_embedded_content_output_generation_timestamps import IndexingEmbeddedContentOutputGenerationTimestamps
from .indexing_embedded_content_render_cache_stats import IndexingEmbeddedContentRenderCacheStats
from .indexing_embedded_content_render_request_config_config_params import (
    IndexingEmbeddedContentRenderRequestConfigConfigParams,
)
from .indexing_embedded_content_rendering_fetch_stats import IndexingEmbeddedContentRenderingFetchStats
from .indexing_embedded_content_rendering_output_metadata_render_engine import (
    IndexingEmbeddedContentRenderingOutputMetadataRenderEngine,
)
from .indexing_embedded_content_selection_result import IndexingEmbeddedContentSelectionResult


class IndexingEmbeddedContentRenderingOutputMetadata(UniversalBaseModel):
    """
    Small values from rendering output. It's stored as a column in alexandria document table. Next tag available: 30
    """

    config_params: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentRenderRequestConfigConfigParams],
        FieldMetadata(alias="configParams"),
        pydantic.Field(alias="configParams"),
    ] = None
    exceptions: typing.Optional[str] = pydantic.Field(default=None)
    """
    The exceptions observed during the rendering. In bit-field encoding of enum values of RenderResponse.RenderingException.
    """

    experimental_render_time_msec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="experimentalRenderTimeMsec"),
        pydantic.Field(
            alias="experimentalRenderTimeMsec",
            description="Total GCU time for rendering the document in millisecond. This data is from render_stats.render_cost_mgcu in RenderResponse proto. Note that this is *experimental* field. Please check with rendering-infra@ if you want to use.",
        ),
    ] = None
    """
    Total GCU time for rendering the document in millisecond. This data is from render_stats.render_cost_mgcu in RenderResponse proto. Note that this is *experimental* field. Please check with rendering-infra@ if you want to use.
    """

    generation_timestamps: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentOutputGenerationTimestamps],
        FieldMetadata(alias="generationTimestamps"),
        pydantic.Field(alias="generationTimestamps"),
    ] = None
    importance: typing.Optional[int] = pydantic.Field(default=None)
    """
    The importance value of the rendered document.
    """

    last_new_content_probing_timestamp: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastNewContentProbingTimestamp"),
        pydantic.Field(
            alias="lastNewContentProbingTimestamp", description="The timestamp of last new content probing."
        ),
    ] = None
    """
    The timestamp of last new content probing.
    """

    new_tokens_percentage_after_rendering: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="newTokensPercentageAfterRendering"),
        pydantic.Field(
            alias="newTokensPercentageAfterRendering",
            description="Percentage of new tokens in the rendered the document content.",
        ),
    ] = None
    """
    Percentage of new tokens in the rendered the document content.
    """

    num_new_tokens_found_in_rendering: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numNewTokensFoundInRendering"),
        pydantic.Field(alias="numNewTokensFoundInRendering"),
    ] = None
    refresh: typing.Optional[bool] = None
    render_cache_stats: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentRenderCacheStats],
        FieldMetadata(alias="renderCacheStats"),
        pydantic.Field(
            alias="renderCacheStats",
            description="A collection of fields to track stats on cache use in the Rendering microservice.",
        ),
    ] = None
    """
    A collection of fields to track stats on cache use in the Rendering microservice.
    """

    render_engine: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentRenderingOutputMetadataRenderEngine],
        FieldMetadata(alias="renderEngine"),
        pydantic.Field(alias="renderEngine"),
    ] = None
    render_event: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoRenderEvent]],
        FieldMetadata(alias="renderEvent"),
        pydantic.Field(alias="renderEvent", description="Different types of events which happened during rendering."),
    ] = None
    """
    Different types of events which happened during rendering.
    """

    render_server_cl: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="renderServerCl"),
        pydantic.Field(alias="renderServerCl", description="The CL from which the render engine was built."),
    ] = None
    """
    The CL from which the render engine was built.
    """

    render_tree_quality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="renderTreeQualityScore"),
        pydantic.Field(alias="renderTreeQualityScore"),
    ] = None
    rendered_snapshot_signature: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="renderedSnapshotSignature"),
        pydantic.Field(
            alias="renderedSnapshotSignature",
            description="Short signature (usually less than 1 KB) which captures a perceptual hash on the rendered image. This is used to determine whether successive renderings should be output. See the library in googlen/snapshot/shared/similarity.* for more info about how this value is interpreted and used.",
        ),
    ] = None
    """
    Short signature (usually less than 1 KB) which captures a perceptual hash on the rendered image. This is used to determine whether successive renderings should be output. See the library in googlen/snapshot/shared/similarity.* for more info about how this value is interpreted and used.
    """

    rendered_time_usec: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="renderedTimeUsec"),
        pydantic.Field(
            alias="renderedTimeUsec",
            description="Current time in microseconds the document is going through rendering system. This field is set regardless of whether the document is being rendered or if we are skipping rendering by using a cache.",
        ),
    ] = None
    """
    Current time in microseconds the document is going through rendering system. This field is set regardless of whether the document is being rendered or if we are skipping rendering by using a cache.
    """

    rendering_fetch_stats: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentRenderingFetchStats],
        FieldMetadata(alias="renderingFetchStats"),
        pydantic.Field(alias="renderingFetchStats"),
    ] = None
    selection_result: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentSelectionResult],
        FieldMetadata(alias="selectionResult"),
        pydantic.Field(
            alias="selectionResult", description="The corpus selection result. Can be used for offline analysis."
        ),
    ] = None
    """
    The corpus selection result. Can be used for offline analysis.
    """

    snapshot_quality_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="snapshotQualityScore"),
        pydantic.Field(
            alias="snapshotQualityScore",
            description="These scores are copied from htmlrender_webkit_headless_proto.Document.",
        ),
    ] = None
    """
    These scores are copied from htmlrender_webkit_headless_proto.Document.
    """

    with_missing_resources: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="withMissingResources"),
        pydantic.Field(
            alias="withMissingResources", description="True if there were any missing resources during the rendering."
        ),
    ] = None
    """
    True if there were any missing resources during the rendering.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
