

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item import (
    GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItem,
)
from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_virtual_walls_item import (
    GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItem,
)


class GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponse(UniversalBaseModel):
    virtual_walls: typing_extensions.Annotated[
        typing.Optional[
            typing.List[GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItem]
        ],
        FieldMetadata(alias="virtualWalls"),
        pydantic.Field(alias="virtualWalls"),
    ] = None
    restricted_zones: typing_extensions.Annotated[
        typing.Optional[
            typing.List[GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItem]
        ],
        FieldMetadata(alias="restrictedZones"),
        pydantic.Field(alias="restrictedZones"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
