

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_device_id import AssistantApiCoreTypesDeviceId
from .assistant_logs_device_media_session_log_media_session_type import (
    AssistantLogsDeviceMediaSessionLogMediaSessionType,
)
from .assistant_logs_device_media_session_log_media_type import AssistantLogsDeviceMediaSessionLogMediaType
from .assistant_logs_device_media_session_log_playback_state import AssistantLogsDeviceMediaSessionLogPlaybackState
from .assistant_logs_device_media_session_log_supported_transport_control_item import (
    AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem,
)


class AssistantLogsDeviceMediaSessionLog(UniversalBaseModel):
    """
    Log about the media session on a device.
    """

    device_id: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesDeviceId],
        FieldMetadata(alias="deviceId"),
        pydantic.Field(alias="deviceId"),
    ] = None
    media_session_type: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceMediaSessionLogMediaSessionType],
        FieldMetadata(alias="mediaSessionType"),
        pydantic.Field(alias="mediaSessionType"),
    ] = None
    media_type: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceMediaSessionLogMediaType],
        FieldMetadata(alias="mediaType"),
        pydantic.Field(
            alias="mediaType",
            description="The type of the media session. If provider does not report this field, we ## compute it by mapping provider type to media type. Here is the mapping: |ProviderType |MediaItemMetadata.Type| |-------------------------------------- |MUSIC |TRACK | |VIDEO |VIDEO | |LIVE_TV |TV_CHANNEL | |AUDIOBOOK |AUDIO_BOOK | |PODCAST |PODCAST_EPISODE | ## |LIVE_STREAMING|VIDEO | ",
        ),
    ] = None
    """
    The type of the media session. If provider does not report this field, we ## compute it by mapping provider type to media type. Here is the mapping: |ProviderType |MediaItemMetadata.Type| |-------------------------------------- |MUSIC |TRACK | |VIDEO |VIDEO | |LIVE_TV |TV_CHANNEL | |AUDIOBOOK |AUDIO_BOOK | |PODCAST |PODCAST_EPISODE | ## |LIVE_STREAMING|VIDEO | 
    """

    playback_state: typing_extensions.Annotated[
        typing.Optional[AssistantLogsDeviceMediaSessionLogPlaybackState],
        FieldMetadata(alias="playbackState"),
        pydantic.Field(alias="playbackState", description="The playback states of the session."),
    ] = None
    """
    The playback states of the session.
    """

    provider_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerMid"),
        pydantic.Field(alias="providerMid", description="The KG mid of the media provider."),
    ] = None
    """
    The KG mid of the media provider.
    """

    supported_transport_control: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantLogsDeviceMediaSessionLogSupportedTransportControlItem]],
        FieldMetadata(alias="supportedTransportControl"),
        pydantic.Field(alias="supportedTransportControl"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
