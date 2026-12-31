

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pa import (
    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa,
)
from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pb import (
    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb,
)
from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pc import (
    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc,
)
from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pd import (
    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd,
)


class PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints(
    UniversalBaseModel
):
    p_a: typing_extensions.Annotated[
        typing.Optional[
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa
        ],
        FieldMetadata(alias="pA"),
        pydantic.Field(alias="pA"),
    ] = None
    p_b: typing_extensions.Annotated[
        typing.Optional[
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb
        ],
        FieldMetadata(alias="pB"),
        pydantic.Field(alias="pB"),
    ] = None
    p_c: typing_extensions.Annotated[
        typing.Optional[
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc
        ],
        FieldMetadata(alias="pC"),
        pydantic.Field(alias="pC"),
    ] = None
    p_d: typing_extensions.Annotated[
        typing.Optional[
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd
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
