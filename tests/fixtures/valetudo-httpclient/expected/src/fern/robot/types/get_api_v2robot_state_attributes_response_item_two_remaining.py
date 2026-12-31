

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2robot_state_attributes_response_item_two_remaining_unit import (
    GetApiV2RobotStateAttributesResponseItemTwoRemainingUnit,
)


class GetApiV2RobotStateAttributesResponseItemTwoRemaining(UniversalBaseModel):
    value: typing.Optional[float] = None
    unit: typing.Optional[GetApiV2RobotStateAttributesResponseItemTwoRemainingUnit] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
