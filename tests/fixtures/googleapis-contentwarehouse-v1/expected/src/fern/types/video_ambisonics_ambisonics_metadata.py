

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_ambisonics_ambisonics_metadata_channel_ordering import VideoAmbisonicsAmbisonicsMetadataChannelOrdering
from .video_ambisonics_ambisonics_metadata_normalization import VideoAmbisonicsAmbisonicsMetadataNormalization
from .video_ambisonics_ambisonics_metadata_type import VideoAmbisonicsAmbisonicsMetadataType


class VideoAmbisonicsAmbisonicsMetadata(UniversalBaseModel):
    channel_map: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="channelMap"),
        pydantic.Field(
            alias="channelMap",
            description="Maps channel indexes of an audio stream to indexes corresponding to the specified ambisonics channel ordering scheme. For example: A 1st order pheriphonic ambisonics format is configured with 4 audio channels corresponding to ambisonic components W, X, Y, Z respectively. The channel_ordering scheme is specified as CHANNEL_ORDERING_ACN (which implies a W, Y, Z, X ordering). Therefore the channel_map is [0, 3, 1, 2].",
        ),
    ] = None
    """
    Maps channel indexes of an audio stream to indexes corresponding to the specified ambisonics channel ordering scheme. For example: A 1st order pheriphonic ambisonics format is configured with 4 audio channels corresponding to ambisonic components W, X, Y, Z respectively. The channel_ordering scheme is specified as CHANNEL_ORDERING_ACN (which implies a W, Y, Z, X ordering). Therefore the channel_map is [0, 3, 1, 2].
    """

    channel_ordering: typing_extensions.Annotated[
        typing.Optional[VideoAmbisonicsAmbisonicsMetadataChannelOrdering],
        FieldMetadata(alias="channelOrdering"),
        pydantic.Field(alias="channelOrdering"),
    ] = None
    non_diegetic_stereo: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="nonDiegeticStereo"), pydantic.Field(alias="nonDiegeticStereo")
    ] = None
    normalization: typing.Optional[VideoAmbisonicsAmbisonicsMetadataNormalization] = None
    num_channels: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numChannels"), pydantic.Field(alias="numChannels")
    ] = None
    order: typing.Optional[int] = None
    type: typing.Optional[VideoAmbisonicsAmbisonicsMetadataType] = None
    version: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
