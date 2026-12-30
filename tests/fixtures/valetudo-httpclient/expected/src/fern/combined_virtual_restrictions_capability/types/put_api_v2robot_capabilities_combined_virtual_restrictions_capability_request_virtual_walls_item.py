

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item_points import (
    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints,
)


class PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem(UniversalBaseModel):
    points: typing.Optional[
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
