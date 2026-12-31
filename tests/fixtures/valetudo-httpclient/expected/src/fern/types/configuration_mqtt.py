

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .configuration_mqtt_connection import ConfigurationMqttConnection
from .configuration_mqtt_customizations import ConfigurationMqttCustomizations
from .configuration_mqtt_identity import ConfigurationMqttIdentity
from .configuration_mqtt_interfaces import ConfigurationMqttInterfaces
from .configuration_mqtt_optional_exposed_capabilities_item import ConfigurationMqttOptionalExposedCapabilitiesItem


class ConfigurationMqtt(UniversalBaseModel):
    enabled: bool
    connection: ConfigurationMqttConnection
    identity: ConfigurationMqttIdentity
    customizations: ConfigurationMqttCustomizations
    interfaces: ConfigurationMqttInterfaces
    optional_exposed_capabilities: typing_extensions.Annotated[
        typing.Optional[typing.List[ConfigurationMqttOptionalExposedCapabilitiesItem]],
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
