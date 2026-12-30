

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2robot_capabilities_current_statistics_capability_response_item_type import (
    GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItemType,
)


class GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem(UniversalBaseModel):
    timestamp: typing.Optional[str] = pydantic.Field(default=None)
    """
    Datetime in ISO8601 format
    """

    type: typing.Optional[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItemType] = None
    value: typing.Optional[float] = None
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
