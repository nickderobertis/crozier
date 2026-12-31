

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mqtt_config_dto_connection import MqttConfigDtoConnection
from .mqtt_config_dto_customizations import MqttConfigDtoCustomizations
from .mqtt_config_dto_identity import MqttConfigDtoIdentity
from .mqtt_config_dto_interfaces import MqttConfigDtoInterfaces
from .mqtt_config_dto_optional_exposed_capabilities_item import MqttConfigDtoOptionalExposedCapabilitiesItem


class MqttConfigDto(UniversalBaseModel):
    enabled: bool
    connection: MqttConfigDtoConnection
    identity: MqttConfigDtoIdentity
    customizations: MqttConfigDtoCustomizations
    interfaces: MqttConfigDtoInterfaces
    optional_exposed_capabilities: typing_extensions.Annotated[
        typing.Optional[typing.List[MqttConfigDtoOptionalExposedCapabilitiesItem]],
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
