

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points import (
    GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPoints,
)
from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_type import (
    GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemType,
)


class GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItem(UniversalBaseModel):
    type: typing.Optional[
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemType
    ] = None
    points: typing.Optional[
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPoints
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
