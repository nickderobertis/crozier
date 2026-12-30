

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_anon_timing_stat_pair import HtmlrenderWebkitHeadlessProtoAnonTimingStatPair
from .htmlrender_webkit_headless_proto_console_log_entry import HtmlrenderWebkitHeadlessProtoConsoleLogEntry
from .htmlrender_webkit_headless_proto_render_stats_counter import HtmlrenderWebkitHeadlessProtoRenderStatsCounter
from .htmlrender_webkit_headless_proto_render_stats_render_engine import (
    HtmlrenderWebkitHeadlessProtoRenderStatsRenderEngine,
)


class HtmlrenderWebkitHeadlessProtoRenderStats(UniversalBaseModel):
    """
    Next id: 17.
    """

    anon_render_fine_timing_stats: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoAnonTimingStatPair]],
        FieldMetadata(alias="anonRenderFineTimingStats"),
        pydantic.Field(
            alias="anonRenderFineTimingStats",
            description="Deliberately non-named fine timing stats. These are all related to each other and unrelated to other timing stats in this message.",
        ),
    ] = None
    """
    Deliberately non-named fine timing stats. These are all related to each other and unrelated to other timing stats in this message.
    """

    console_log_entry: typing_extensions.Annotated[
        typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoConsoleLogEntry]],
        FieldMetadata(alias="consoleLogEntry"),
        pydantic.Field(
            alias="consoleLogEntry",
            description="Any messages logged by the renderer to the console. Note that we capture a subset of the messages logged by the renderer here to avoid explosion.",
        ),
    ] = None
    """
    Any messages logged by the renderer to the console. Note that we capture a subset of the messages logged by the renderer here to avoid explosion.
    """

    counter: typing.Optional[typing.List[HtmlrenderWebkitHeadlessProtoRenderStatsCounter]] = None
    document_build_time_msec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="documentBuildTimeMsec"),
        pydantic.Field(
            alias="documentBuildTimeMsec", description="Time to build document and render tree response data."
        ),
    ] = None
    """
    Time to build document and render tree response data.
    """

    dropped_log_entry_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="droppedLogEntryCount"),
        pydantic.Field(
            alias="droppedLogEntryCount",
            description="Number of dropped log messages. Since we capture only a subset of the messages in console_log_entry this field is included just so that the consumers can get an idea of how many actual attempts were made by the renderer.",
        ),
    ] = None
    """
    Number of dropped log messages. Since we capture only a subset of the messages in console_log_entry this field is included just so that the consumers can get an idea of how many actual attempts were made by the renderer.
    """

    image_encoding_time_msec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="imageEncodingTimeMsec"),
        pydantic.Field(alias="imageEncodingTimeMsec", description="Image encoding (e.g. raw -> PNG) time."),
    ] = None
    """
    Image encoding (e.g. raw -> PNG) time.
    """

    image_scaling_time_msec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="imageScalingTimeMsec"),
        pydantic.Field(alias="imageScalingTimeMsec", description="Image scaling time."),
    ] = None
    """
    Image scaling time.
    """

    layout_time_msec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="layoutTimeMsec"),
        pydantic.Field(
            alias="layoutTimeMsec",
            description="Time from starting render to document finished loading. This includes all fetches, parsing, decoding, running JavaScript, etc.",
        ),
    ] = None
    """
    Time from starting render to document finished loading. This includes all fetches, parsing, decoding, running JavaScript, etc.
    """

    paint_time_msec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="paintTimeMsec"),
        pydantic.Field(alias="paintTimeMsec", description="Time required to paint a document into our buffer."),
    ] = None
    """
    Time required to paint a document into our buffer.
    """

    render_cost_mgcu: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="renderCostMgcu"),
        pydantic.Field(
            alias="renderCostMgcu", description="Total cost this render spent running and RPC cost in milliGCUs."
        ),
    ] = None
    """
    Total cost this render spent running and RPC cost in milliGCUs.
    """

    render_engine: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoRenderStatsRenderEngine],
        FieldMetadata(alias="renderEngine"),
        pydantic.Field(alias="renderEngine", description="Render engine used to render this document."),
    ] = None
    """
    Render engine used to render this document.
    """

    render_running_time_msec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="renderRunningTimeMsec"),
        pydantic.Field(
            alias="renderRunningTimeMsec", description="Total CPU time this render spent running in milliseconds."
        ),
    ] = None
    """
    Total CPU time this render spent running in milliseconds.
    """

    render_server_baseline_cl: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="renderServerBaselineCl"),
        pydantic.Field(alias="renderServerBaselineCl", description="The CL from which the render engine was built."),
    ] = None
    """
    The CL from which the render engine was built.
    """

    render_time_msec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="renderTimeMsec"),
        pydantic.Field(
            alias="renderTimeMsec", description="Total wall time taken to render a document in milliseconds."
        ),
    ] = None
    """
    Total wall time taken to render a document in milliseconds.
    """

    sandbox_render_time_msec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sandboxRenderTimeMsec"),
        pydantic.Field(
            alias="sandboxRenderTimeMsec",
            description="Total time spent in the sandbox in milliseconds. This time includes all phases measured individually below.",
        ),
    ] = None
    """
    Total time spent in the sandbox in milliseconds. This time includes all phases measured individually below.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
