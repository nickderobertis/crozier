

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_zone_cleaning_capability_properties_response_iteration_count import (
    GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseIterationCount,
)
from .get_api_v2robot_capabilities_zone_cleaning_capability_properties_response_zone_count import (
    GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseZoneCount,
)


class GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse(UniversalBaseModel):
    zone_count: typing_extensions.Annotated[
        GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseZoneCount,
        FieldMetadata(alias="zoneCount"),
        pydantic.Field(alias="zoneCount"),
    ]
    iteration_count: typing_extensions.Annotated[
        GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponseIterationCount,
        FieldMetadata(alias="iterationCount"),
        pydantic.Field(alias="iterationCount"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
