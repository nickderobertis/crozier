

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_message_capabilities_supported_recipient_types_item import (
    AssistantApiMessageCapabilitiesSupportedRecipientTypesItem,
)


class AssistantApiMessageCapabilities(UniversalBaseModel):
    fallback_to_tethered_device_app_capabilities: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fallbackToTetheredDeviceAppCapabilities"),
        pydantic.Field(
            alias="fallbackToTetheredDeviceAppCapabilities",
            description="If true, APP_ID queries initiated by this device should fall back to execution on the tethered device if it's available and if the primary device cannot perform the action (e.g. due to the app not being installed).",
        ),
    ] = None
    """
    If true, APP_ID queries initiated by this device should fall back to execution on the tethered device if it's available and if the primary device cannot perform the action (e.g. due to the app not being installed).
    """

    prefer_targeting_primary_device: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="preferTargetingPrimaryDevice"),
        pydantic.Field(
            alias="preferTargetingPrimaryDevice",
            description="For chat_message.SEND targeting, when either the primary or secondary (tethered) device is capable of handling the chat_message.SEND action, prefer targeting it to the primary device.",
        ),
    ] = None
    """
    For chat_message.SEND targeting, when either the primary or secondary (tethered) device is capable of handling the chat_message.SEND action, prefer targeting it to the primary device.
    """

    supported_recipient_types: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiMessageCapabilitiesSupportedRecipientTypesItem]],
        FieldMetadata(alias="supportedRecipientTypes"),
        pydantic.Field(alias="supportedRecipientTypes", description="Should only be checked if nonempty."),
    ] = None
    """
    Should only be checked if nonempty.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
