

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_virtual_walls_item_points_pa import (
    GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPointsPa,
)
from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_virtual_walls_item_points_pb import (
    GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPointsPb,
)


class GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPoints(UniversalBaseModel):
    p_a: typing_extensions.Annotated[
        typing.Optional[GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPointsPa],
        FieldMetadata(alias="pA"),
        pydantic.Field(alias="pA"),
    ] = None
    p_b: typing_extensions.Annotated[
        typing.Optional[GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPointsPb],
        FieldMetadata(alias="pB"),
        pydantic.Field(alias="pB"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
