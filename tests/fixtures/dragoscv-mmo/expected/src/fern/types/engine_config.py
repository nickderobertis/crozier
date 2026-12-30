

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .audio_backend import AudioBackend
from .scale_config import ScaleConfig


class EngineConfig(UniversalBaseModel):
    input_device_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="inputDeviceId"), pydantic.Field(alias="inputDeviceId")
    ] = None
    output_device_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="outputDeviceId"), pydantic.Field(alias="outputDeviceId")
    ] = None
    sample_rate: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="sampleRate"), pydantic.Field(alias="sampleRate")
    ] = None
    frame_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="frameSize"), pydantic.Field(alias="frameSize")
    ] = None
    backend: typing.Optional[AudioBackend] = None
    auto_correct: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="autoCorrect"), pydantic.Field(alias="autoCorrect")
    ] = None
    formant_preserve: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="formantPreserve"), pydantic.Field(alias="formantPreserve")
    ] = None
    scale: typing.Optional[ScaleConfig] = None
    minimize_latency: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="minimizeLatency"), pydantic.Field(alias="minimizeLatency")
    ] = None
    realtime_schedule: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="realtimeSchedule"), pydantic.Field(alias="realtimeSchedule")
    ] = None
    exclusive_mode: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="exclusiveMode"), pydantic.Field(alias="exclusiveMode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
