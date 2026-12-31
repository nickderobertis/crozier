

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_current_statistics_capability_properties_response_available_statistics_item import (
    GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponseAvailableStatisticsItem,
)


class GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse(UniversalBaseModel):
    available_statistics: typing_extensions.Annotated[
        typing.Optional[
            typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponseAvailableStatisticsItem]
        ],
        FieldMetadata(alias="availableStatistics"),
        pydantic.Field(alias="availableStatistics"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
