

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2valetudo_config_interfaces_mqtt_response_connection import (
    GetApiV2ValetudoConfigInterfacesMqttResponseConnection,
)
from .get_api_v2valetudo_config_interfaces_mqtt_response_customizations import (
    GetApiV2ValetudoConfigInterfacesMqttResponseCustomizations,
)
from .get_api_v2valetudo_config_interfaces_mqtt_response_identity import (
    GetApiV2ValetudoConfigInterfacesMqttResponseIdentity,
)
from .get_api_v2valetudo_config_interfaces_mqtt_response_interfaces import (
    GetApiV2ValetudoConfigInterfacesMqttResponseInterfaces,
)
from .get_api_v2valetudo_config_interfaces_mqtt_response_optional_exposed_capabilities_item import (
    GetApiV2ValetudoConfigInterfacesMqttResponseOptionalExposedCapabilitiesItem,
)


class GetApiV2ValetudoConfigInterfacesMqttResponse(UniversalBaseModel):
    enabled: bool
    connection: GetApiV2ValetudoConfigInterfacesMqttResponseConnection
    identity: GetApiV2ValetudoConfigInterfacesMqttResponseIdentity
    customizations: GetApiV2ValetudoConfigInterfacesMqttResponseCustomizations
    interfaces: GetApiV2ValetudoConfigInterfacesMqttResponseInterfaces
    optional_exposed_capabilities: typing_extensions.Annotated[
        typing.Optional[typing.List[GetApiV2ValetudoConfigInterfacesMqttResponseOptionalExposedCapabilitiesItem]],
        FieldMetadata(alias="optionalExposedCapabilities"),
        pydantic.Field(alias="optionalExposedCapabilities"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
