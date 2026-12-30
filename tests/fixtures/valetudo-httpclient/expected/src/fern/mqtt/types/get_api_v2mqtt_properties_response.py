

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2mqtt_properties_response_defaults import GetApiV2MqttPropertiesResponseDefaults


class GetApiV2MqttPropertiesResponse(UniversalBaseModel):
    defaults: typing.Optional[GetApiV2MqttPropertiesResponseDefaults] = None
    optional_exposable_capabilities: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="optionalExposableCapabilities"),
        pydantic.Field(alias="optionalExposableCapabilities"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
