

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_call_capabilities_call_formats_item import AssistantApiCallCapabilitiesCallFormatsItem
from .assistant_api_call_capabilities_call_mediums_item import AssistantApiCallCapabilitiesCallMediumsItem
from .assistant_api_call_capabilities_call_options_item import AssistantApiCallCapabilitiesCallOptionsItem
from .assistant_api_call_capabilities_supported_recipient_types_item import (
    AssistantApiCallCapabilitiesSupportedRecipientTypesItem,
)


class AssistantApiCallCapabilities(UniversalBaseModel):
    """
    CallCapabilities supported by a surface. See go/call-capabilities. Next ID: 7
    """

    call_formats: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiCallCapabilitiesCallFormatsItem]],
        FieldMetadata(alias="callFormats"),
        pydantic.Field(alias="callFormats", description="The supported call formats on the surface."),
    ] = None
    """
    The supported call formats on the surface.
    """

    call_mediums: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiCallCapabilitiesCallMediumsItem]],
        FieldMetadata(alias="callMediums"),
        pydantic.Field(alias="callMediums", description="The supported call mediums on the surface."),
    ] = None
    """
    The supported call mediums on the surface.
    """

    call_options: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiCallCapabilitiesCallOptionsItem]],
        FieldMetadata(alias="callOptions"),
        pydantic.Field(
            alias="callOptions",
            description="The call options this surface can provide. For example, SPEAKERPHONE is available on Android OPA while iOPA doesn't support it yet.",
        ),
    ] = None
    """
    The call options this surface can provide. For example, SPEAKERPHONE is available on Android OPA while iOPA doesn't support it yet.
    """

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

    supported_recipient_types: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantApiCallCapabilitiesSupportedRecipientTypesItem]],
        FieldMetadata(alias="supportedRecipientTypes"),
        pydantic.Field(alias="supportedRecipientTypes", description="Should only be checked if nonempty."),
    ] = None
    """
    Should only be checked if nonempty.
    """

    supports_duo_email_endpoint: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsDuoEmailEndpoint"),
        pydantic.Field(alias="supportsDuoEmailEndpoint"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
