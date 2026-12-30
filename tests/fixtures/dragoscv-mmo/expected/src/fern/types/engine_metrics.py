

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EngineMetrics(UniversalBaseModel):
    running: bool
    backend: str
    sample_rate: typing_extensions.Annotated[int, FieldMetadata(alias="sampleRate"), pydantic.Field(alias="sampleRate")]
    frame_size: typing_extensions.Annotated[int, FieldMetadata(alias="frameSize"), pydantic.Field(alias="frameSize")]
    stream_latency_frames: typing_extensions.Annotated[
        int, FieldMetadata(alias="streamLatencyFrames"), pydantic.Field(alias="streamLatencyFrames")
    ]
    stream_latency_ms: typing_extensions.Annotated[
        float, FieldMetadata(alias="streamLatencyMs"), pydantic.Field(alias="streamLatencyMs")
    ]
    dsp_block_max_ms: typing_extensions.Annotated[
        float, FieldMetadata(alias="dspBlockMaxMs"), pydantic.Field(alias="dspBlockMaxMs")
    ]
    dsp_block_avg_ms: typing_extensions.Annotated[
        float, FieldMetadata(alias="dspBlockAvgMs"), pydantic.Field(alias="dspBlockAvgMs")
    ]
    underruns: int
    callback_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="callbackCount"), pydantic.Field(alias="callbackCount")
    ]
    input_channels: typing_extensions.Annotated[
        int, FieldMetadata(alias="inputChannels"), pydantic.Field(alias="inputChannels")
    ]
    output_channels: typing_extensions.Annotated[
        int, FieldMetadata(alias="outputChannels"), pydantic.Field(alias="outputChannels")
    ]
    last_error: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastError"), pydantic.Field(alias="lastError")
    ] = None
    output_buffer_depth_ms: typing_extensions.Annotated[
        float, FieldMetadata(alias="outputBufferDepthMs"), pydantic.Field(alias="outputBufferDepthMs")
    ]
    buffer_flushes: typing_extensions.Annotated[
        int, FieldMetadata(alias="bufferFlushes"), pydantic.Field(alias="bufferFlushes")
    ]
    in_peak: typing_extensions.Annotated[float, FieldMetadata(alias="inPeak"), pydantic.Field(alias="inPeak")]
    out_peak: typing_extensions.Annotated[float, FieldMetadata(alias="outPeak"), pydantic.Field(alias="outPeak")]
    in_rms: typing_extensions.Annotated[float, FieldMetadata(alias="inRms"), pydantic.Field(alias="inRms")]
    out_rms: typing_extensions.Annotated[float, FieldMetadata(alias="outRms"), pydantic.Field(alias="outRms")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
