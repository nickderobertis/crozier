

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_consumable_monitoring_capability_properties_response_available_consumables_item import (
    GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponseAvailableConsumablesItem,
)


class GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponse(UniversalBaseModel):
    available_consumables: typing_extensions.Annotated[
        typing.Optional[
            typing.List[
                GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityPropertiesResponseAvailableConsumablesItem
            ]
        ],
        FieldMetadata(alias="availableConsumables"),
        pydantic.Field(alias="availableConsumables"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
