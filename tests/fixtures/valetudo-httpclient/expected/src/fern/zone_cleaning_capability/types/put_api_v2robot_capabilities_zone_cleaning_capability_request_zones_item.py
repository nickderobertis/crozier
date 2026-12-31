

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item_points import (
    PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints,
)


class PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem(UniversalBaseModel):
    points: typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="metaData"), pydantic.Field(alias="metaData")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
