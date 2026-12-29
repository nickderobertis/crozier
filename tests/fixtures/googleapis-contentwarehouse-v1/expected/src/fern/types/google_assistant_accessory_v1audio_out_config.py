

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_accessory_v1audio_out_config_audio_mode import GoogleAssistantAccessoryV1AudioOutConfigAudioMode
from .google_assistant_accessory_v1audio_out_config_audio_routing_mode import (
    GoogleAssistantAccessoryV1AudioOutConfigAudioRoutingMode,
)
from .google_assistant_accessory_v1audio_out_config_encoding import GoogleAssistantAccessoryV1AudioOutConfigEncoding


class GoogleAssistantAccessoryV1AudioOutConfig(UniversalBaseModel):
    """
    Specifies the desired format for the server to use when it returns `audio_out` messages.
    """

    audio_mode: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantAccessoryV1AudioOutConfigAudioMode],
        FieldMetadata(alias="audioMode"),
        pydantic.Field(alias="audioMode", description="Current audio mode on the device while issuing the query."),
    ] = None
    """
    Current audio mode on the device while issuing the query.
    """

    audio_routing_mode: typing_extensions.Annotated[
        typing.Optional[GoogleAssistantAccessoryV1AudioOutConfigAudioRoutingMode],
        FieldMetadata(alias="audioRoutingMode"),
        pydantic.Field(
            alias="audioRoutingMode", description="Current audio routing on the device while issuing the query."
        ),
    ] = None
    """
    Current audio routing on the device while issuing the query.
    """

    encoding: typing.Optional[GoogleAssistantAccessoryV1AudioOutConfigEncoding] = pydantic.Field(default=None)
    """
    *Required* The encoding of audio data to be returned in all `audio_out` messages.
    """

    preferred_bitrate_bps: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="preferredBitrateBps"),
        pydantic.Field(
            alias="preferredBitrateBps",
            description="*Optional* Specifies preferred encoding bitrate (bits-per-second). Currently this is only implemented for OGG_OPUS for bitrates of 12000, 16000, 24000, 32000. If not specified, OGG_OPUS defaults to 32000.",
        ),
    ] = None
    """
    *Optional* Specifies preferred encoding bitrate (bits-per-second). Currently this is only implemented for OGG_OPUS for bitrates of 12000, 16000, 24000, 32000. If not specified, OGG_OPUS defaults to 32000.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
