

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points import (
    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints,
)
from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_type import (
    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType,
)


class PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem(UniversalBaseModel):
    type: typing.Optional[
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType
    ] = None
    points: typing.Optional[
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
