

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoMediaOverviewDataOverview(UniversalBaseModel):
    """
    Data stream description with no PII. Currently used by originals replacement pipeline to exclude all clips that have data streams. Fields in proto are used to exclude clips with certain types of data streams.
    """

    has_camera_motion_metadata: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasCameraMotionMetadata"),
        pydantic.Field(
            alias="hasCameraMotionMetadata",
            description="Whether the data stream has camera motion metadata (dynamic) or not (static). Some Wally/VR180 videos do.",
        ),
    ] = None
    """
    Whether the data stream has camera motion metadata (dynamic) or not (static). Some Wally/VR180 videos do.
    """

    has_ozo_audio: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasOzoAudio"),
        pydantic.Field(
            alias="hasOzoAudio",
            description="If true, source contains metadata for OZO spatial audio support. See b/62393568 for more information about the OZO spatial audio format. Note that SpatialAudioMode is independent of this format.",
        ),
    ] = None
    """
    If true, source contains metadata for OZO spatial audio support. See b/62393568 for more information about the OZO spatial audio format. Note that SpatialAudioMode is independent of this format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
