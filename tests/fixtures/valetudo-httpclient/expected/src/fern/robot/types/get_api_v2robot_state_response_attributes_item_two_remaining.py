

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2robot_state_response_attributes_item_two_remaining_unit import (
    GetApiV2RobotStateResponseAttributesItemTwoRemainingUnit,
)


class GetApiV2RobotStateResponseAttributesItemTwoRemaining(UniversalBaseModel):
    value: typing.Optional[float] = None
    unit: typing.Optional[GetApiV2RobotStateResponseAttributesItemTwoRemainingUnit] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
