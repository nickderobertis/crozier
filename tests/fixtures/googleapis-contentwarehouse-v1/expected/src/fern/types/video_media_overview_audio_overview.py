

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_media_overview_audio_overview_spatial_audio_mode import VideoMediaOverviewAudioOverviewSpatialAudioMode


class VideoMediaOverviewAudioOverview(UniversalBaseModel):
    """
    Audio stream description with no PII.
    """

    channels: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of audio channels.
    """

    content_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentType"),
        pydantic.Field(
            alias="contentType",
            description='Content type of the audio track extracted from VSI. This is only populated with valid "acont" xtag values at the moment, i.e., if VSI reports an invalid string, we ignore it. Supported acont xtag values can be found in google3/video/storage/common/xtag_validation.cc. Examples: "original", "dubbed", "descriptive", "commentary", etc.',
        ),
    ] = None
    """
    Content type of the audio track extracted from VSI. This is only populated with valid "acont" xtag values at the moment, i.e., if VSI reports an invalid string, we ignore it. Supported acont xtag values can be found in google3/video/storage/common/xtag_validation.cc. Examples: "original", "dubbed", "descriptive", "commentary", etc.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    Language of the audio track extracted from VSI. Populated if it's deemed a valid code by ISO639-2b, ISO639-2t or III library.
    """

    loudness1770lkfs: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="loudness1770Lkfs"), pydantic.Field(alias="loudness1770Lkfs")
    ] = None
    rounded_up_original_duration_sec: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="roundedUpOriginalDurationSec"),
        pydantic.Field(
            alias="roundedUpOriginalDurationSec",
            description="Approximate audio length, has the same caveats as its video equivalent.",
        ),
    ] = None
    """
    Approximate audio length, has the same caveats as its video equivalent.
    """

    spatial_audio_mode: typing_extensions.Annotated[
        typing.Optional[VideoMediaOverviewAudioOverviewSpatialAudioMode],
        FieldMetadata(alias="spatialAudioMode"),
        pydantic.Field(alias="spatialAudioMode"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
