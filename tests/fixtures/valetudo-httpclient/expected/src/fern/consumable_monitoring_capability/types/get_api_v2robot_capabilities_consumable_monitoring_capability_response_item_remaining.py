

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2robot_capabilities_consumable_monitoring_capability_response_item_remaining_unit import (
    GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItemRemainingUnit,
)


class GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItemRemaining(UniversalBaseModel):
    value: typing.Optional[float] = None
    unit: typing.Optional[GetApiV2RobotCapabilitiesConsumableMonitoringCapabilityResponseItemRemainingUnit] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
