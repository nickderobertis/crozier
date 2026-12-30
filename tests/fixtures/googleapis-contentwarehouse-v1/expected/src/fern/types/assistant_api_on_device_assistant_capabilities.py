

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiOnDeviceAssistantCapabilities(UniversalBaseModel):
    """
    Definitions of on-device assistant capabilities.
    """

    is_local_network_arbitration_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLocalNetworkArbitrationSupported"),
        pydantic.Field(
            alias="isLocalNetworkArbitrationSupported",
            description="Capabilities related to local network arbitration (go/local-network-arbitration). Indicates if the device is capable of being a host device in the LAN whiling doing local network arbitration.",
        ),
    ] = None
    """
    Capabilities related to local network arbitration (go/local-network-arbitration). Indicates if the device is capable of being a host device in the LAN whiling doing local network arbitration.
    """

    is_on_device_arbitration_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOnDeviceArbitrationSupported"),
        pydantic.Field(
            alias="isOnDeviceArbitrationSupported",
            description="Capabilities related to on-device arbitration(go/arbitration-on-device).",
        ),
    ] = None
    """
    Capabilities related to on-device arbitration(go/arbitration-on-device).
    """

    is_on_device_assistant_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOnDeviceAssistantSupported"),
        pydantic.Field(
            alias="isOnDeviceAssistantSupported",
            description="Indicates if on-device assistant is enabled on this device. Example usecases: NGA (go/nga) or Marble (go/marble).",
        ),
    ] = None
    """
    Indicates if on-device assistant is enabled on this device. Example usecases: NGA (go/nga) or Marble (go/marble).
    """

    is_on_device_understanding_supported: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isOnDeviceUnderstandingSupported"),
        pydantic.Field(
            alias="isOnDeviceUnderstandingSupported",
            description="This may be used by NGA. E.g. if understanding happens on device, we can have more aggressive logic when fulfilling some features on the server side, like teleport.",
        ),
    ] = None
    """
    This may be used by NGA. E.g. if understanding happens on device, we can have more aggressive logic when fulfilling some features on the server side, like teleport.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
