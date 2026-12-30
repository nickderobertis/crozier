

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiGcmCapabilities(UniversalBaseModel):
    """
    Capabilities related to GCM.
    """

    gcm_registration_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gcmRegistrationId"),
        pydantic.Field(
            alias="gcmRegistrationId",
            description="GCM registration id for the device. Used to pass messages to the device.",
        ),
    ] = None
    """
    GCM registration id for the device. Used to pass messages to the device.
    """

    supports_assistant_gcm: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsAssistantGcm"),
        pydantic.Field(
            alias="supportsAssistantGcm",
            description="Assistant supports GCM on the device. ClientOps can be sent to it over GCM and will be executed.",
        ),
    ] = None
    """
    Assistant supports GCM on the device. ClientOps can be sent to it over GCM and will be executed.
    """

    supports_client_input_over_gcm: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsClientInputOverGcm"),
        pydantic.Field(
            alias="supportsClientInputOverGcm",
            description="If it is set to true, then it indicates to server that device is capable of receiving a GCM payload with serialized client input. The client input will be sent back to Assistant Server over conversation protocol.",
        ),
    ] = None
    """
    If it is set to true, then it indicates to server that device is capable of receiving a GCM payload with serialized client input. The client input will be sent back to Assistant Server over conversation protocol.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
