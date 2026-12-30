

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pa import (
    PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa,
)
from .put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pb import (
    PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb,
)
from .put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pc import (
    PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc,
)
from .put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points_pd import (
    PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd,
)


class PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints(UniversalBaseModel):
    p_a: typing_extensions.Annotated[
        typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa],
        FieldMetadata(alias="pA"),
        pydantic.Field(alias="pA"),
    ] = None
    p_b: typing_extensions.Annotated[
        typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb],
        FieldMetadata(alias="pB"),
        pydantic.Field(alias="pB"),
    ] = None
    p_c: typing_extensions.Annotated[
        typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc],
        FieldMetadata(alias="pC"),
        pydantic.Field(alias="pC"),
    ] = None
    p_d: typing_extensions.Annotated[
        typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd],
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
