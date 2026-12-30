

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item_points_pa import (
    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPa,
)
from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item_points_pb import (
    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPb,
)


class PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints(UniversalBaseModel):
    p_a: typing_extensions.Annotated[
        typing.Optional[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPa],
        FieldMetadata(alias="pA"),
        pydantic.Field(alias="pA"),
    ] = None
    p_b: typing_extensions.Annotated[
        typing.Optional[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPb],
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
