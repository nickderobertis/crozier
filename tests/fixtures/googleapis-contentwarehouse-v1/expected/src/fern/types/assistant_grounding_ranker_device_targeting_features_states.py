

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_grounding_ranker_device_targeting_features_states_distance import (
    AssistantGroundingRankerDeviceTargetingFeaturesStatesDistance,
)
from .assistant_grounding_ranker_device_targeting_features_states_media_focus_state_from_hearing_device import (
    AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromHearingDevice,
)
from .assistant_grounding_ranker_device_targeting_features_states_media_focus_state_from_local_device import (
    AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromLocalDevice,
)


class AssistantGroundingRankerDeviceTargetingFeaturesStates(UniversalBaseModel):
    """
    The states of the device. They are dynamic and may change based on the current context. Next ID: 15
    """

    distance: typing.Optional[AssistantGroundingRankerDeviceTargetingFeaturesStatesDistance] = pydantic.Field(
        default=None
    )
    """
    The distance of the device relative to others that hear the user's OKG.
    """

    has_buffering_media_session: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasBufferingMediaSession"),
        pydantic.Field(
            alias="hasBufferingMediaSession",
            description="Indicates that the device is running a media session that is currently buffering.",
        ),
    ] = None
    """
    Indicates that the device is running a media session that is currently buffering.
    """

    has_paused_media_session: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasPausedMediaSession"),
        pydantic.Field(
            alias="hasPausedMediaSession",
            description="Indicates that the device is running a media session that is currently paused.",
        ),
    ] = None
    """
    Indicates that the device is running a media session that is currently paused.
    """

    has_playing_media_session: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasPlayingMediaSession"),
        pydantic.Field(
            alias="hasPlayingMediaSession",
            description="Indicates that the device is running a media session that is currently playing.",
        ),
    ] = None
    """
    Indicates that the device is running a media session that is currently playing.
    """

    in_same_room_as_hearing_device: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inSameRoomAsHearingDevice"),
        pydantic.Field(
            alias="inSameRoomAsHearingDevice",
            description="Indicates whether or not the device is in the same room as any hearing devices. Does not consider the device itself or the local device as a hearing device. If no valid hearing devices, this field is not set.",
        ),
    ] = None
    """
    Indicates whether or not the device is in the same room as any hearing devices. Does not consider the device itself or the local device as a hearing device. If no valid hearing devices, this field is not set.
    """

    in_same_room_as_local_device: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inSameRoomAsLocalDevice"),
        pydantic.Field(
            alias="inSameRoomAsLocalDevice",
            description="Indicates whether or not the device is in the same room as the local device. If the device is the local device, this field is not set.",
        ),
    ] = None
    """
    Indicates whether or not the device is in the same room as the local device. If the device is the local device, this field is not set.
    """

    in_same_structure_as_hearing_device: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inSameStructureAsHearingDevice"),
        pydantic.Field(
            alias="inSameStructureAsHearingDevice",
            description="Indicates whether or not the device is in the same structure as any hearing devices. Does not consider the device itself or the local device as a hearing device. If no valid hearing devices, this field is not set.",
        ),
    ] = None
    """
    Indicates whether or not the device is in the same structure as any hearing devices. Does not consider the device itself or the local device as a hearing device. If no valid hearing devices, this field is not set.
    """

    in_same_structure_as_local_device: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="inSameStructureAsLocalDevice"),
        pydantic.Field(
            alias="inSameStructureAsLocalDevice",
            description="Indicates whether or not the device is in the same structure as the local device. If the device is the local device, this field is not set.",
        ),
    ] = None
    """
    Indicates whether or not the device is in the same structure as the local device. If the device is the local device, this field is not set.
    """

    is_docked: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDocked"),
        pydantic.Field(alias="isDocked", description="Indicate whether the device is docked on a base."),
    ] = None
    """
    Indicate whether the device is docked on a base.
    """

    is_local: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLocal"),
        pydantic.Field(
            alias="isLocal",
            description='Whether the device is a local device, i.e. the device that heard OKG from a user and is processed by an assistant pipeline. If multiple devices heard OKG (MDA case), each hearing device would be considered a local device in its own assistant pipeline. Example: A user says "OKG, play music on TV" to Google Home, and music is played on the TV. Google home is considered a local device, while TV is considered a remote device. Timestamp of when the device was last used. Should correspond to when the AssistantRequestParams (in ASSISTANT_SNAPSHOT corpus) were last written for this device.',
        ),
    ] = None
    """
    Whether the device is a local device, i.e. the device that heard OKG from a user and is processed by an assistant pipeline. If multiple devices heard OKG (MDA case), each hearing device would be considered a local device in its own assistant pipeline. Example: A user says "OKG, play music on TV" to Google Home, and music is played on the TV. Google home is considered a local device, while TV is considered a remote device. Timestamp of when the device was last used. Should correspond to when the AssistantRequestParams (in ASSISTANT_SNAPSHOT corpus) were last written for this device.
    """

    is_locked: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLocked"),
        pydantic.Field(alias="isLocked", description="Indicate whether the device is locked."),
    ] = None
    """
    Indicate whether the device is locked.
    """

    is_tethered: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isTethered"),
        pydantic.Field(alias="isTethered", description="Indicate whether the device is tethered to another device."),
    ] = None
    """
    Indicate whether the device is tethered to another device.
    """

    media_focus_state_from_hearing_device: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromHearingDevice],
        FieldMetadata(alias="mediaFocusStateFromHearingDevice"),
        pydantic.Field(
            alias="mediaFocusStateFromHearingDevice",
            description="Indicates the state of media focus from a separate non-local hearing device.",
        ),
    ] = None
    """
    Indicates the state of media focus from a separate non-local hearing device.
    """

    media_focus_state_from_local_device: typing_extensions.Annotated[
        typing.Optional[AssistantGroundingRankerDeviceTargetingFeaturesStatesMediaFocusStateFromLocalDevice],
        FieldMetadata(alias="mediaFocusStateFromLocalDevice"),
        pydantic.Field(
            alias="mediaFocusStateFromLocalDevice",
            description="Indicates the state of media focus from a separate local device.",
        ),
    ] = None
    """
    Indicates the state of media focus from a separate local device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
