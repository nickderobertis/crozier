

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pa import (
    GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPa,
)
from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pb import (
    GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPb,
)
from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pc import (
    GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPc,
)
from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pd import (
    GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPd,
)


class GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPoints(
    UniversalBaseModel
):
    p_a: typing_extensions.Annotated[
        typing.Optional[
            GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPa
        ],
        FieldMetadata(alias="pA"),
        pydantic.Field(alias="pA"),
    ] = None
    p_b: typing_extensions.Annotated[
        typing.Optional[
            GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPb
        ],
        FieldMetadata(alias="pB"),
        pydantic.Field(alias="pB"),
    ] = None
    p_c: typing_extensions.Annotated[
        typing.Optional[
            GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPc
        ],
        FieldMetadata(alias="pC"),
        pydantic.Field(alias="pC"),
    ] = None
    p_d: typing_extensions.Annotated[
        typing.Optional[
            GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPd
        ],
        FieldMetadata(alias="pD"),
        pydantic.Field(alias="pD"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
