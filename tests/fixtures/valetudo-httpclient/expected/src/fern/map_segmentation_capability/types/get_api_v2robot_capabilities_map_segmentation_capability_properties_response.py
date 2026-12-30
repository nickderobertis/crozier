

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_map_segmentation_capability_properties_response_iteration_count import (
    GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponseIterationCount,
)


class GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse(UniversalBaseModel):
    iteration_count: typing_extensions.Annotated[
        GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponseIterationCount,
        FieldMetadata(alias="iterationCount"),
        pydantic.Field(alias="iterationCount"),
    ]
    custom_order_supported: typing_extensions.Annotated[
        bool, FieldMetadata(alias="customOrderSupported"), pydantic.Field(alias="customOrderSupported")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
