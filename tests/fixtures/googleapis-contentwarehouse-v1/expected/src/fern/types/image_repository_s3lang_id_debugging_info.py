

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .speech_wave_header import SpeechWaveHeader


class ImageRepositoryS3LangIdDebuggingInfo(UniversalBaseModel):
    """
    For debugging only.
    """

    audio_input_cap: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="audioInputCap"),
        pydantic.Field(alias="audioInputCap", description="Audio input processing cap."),
    ] = None
    """
    Audio input processing cap.
    """

    failed_segments: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="failedSegments"),
        pydantic.Field(
            alias="failedSegments",
            description="Number of failed segments. Successful segments are stored in `langid_signals_for_segment`.",
        ),
    ] = None
    """
    Number of failed segments. Successful segments are stored in `langid_signals_for_segment`.
    """

    processed_segments: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="processedSegments"),
        pydantic.Field(alias="processedSegments", description="Number of processed segments."),
    ] = None
    """
    Number of processed segments.
    """

    segment_duration: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="segmentDuration"),
        pydantic.Field(
            alias="segmentDuration", description="Duration of each segment (except for the last one if capped)."
        ),
    ] = None
    """
    Duration of each segment (except for the last one if capped).
    """

    segment_stride: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="segmentStride"),
        pydantic.Field(alias="segmentStride", description="If >1, every N segment is processed."),
    ] = None
    """
    If >1, every N segment is processed.
    """

    wave_header: typing_extensions.Annotated[
        typing.Optional[SpeechWaveHeader],
        FieldMetadata(alias="waveHeader"),
        pydantic.Field(alias="waveHeader", description="Wave header of the audio input."),
    ] = None
    """
    Wave header of the audio input.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
