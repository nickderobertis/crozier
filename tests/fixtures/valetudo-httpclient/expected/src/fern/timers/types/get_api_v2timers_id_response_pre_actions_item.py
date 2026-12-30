

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2timers_id_response_pre_actions_item_params import GetApiV2TimersIdResponsePreActionsItemParams
from .get_api_v2timers_id_response_pre_actions_item_type import GetApiV2TimersIdResponsePreActionsItemType


class GetApiV2TimersIdResponsePreActionsItem(UniversalBaseModel):
    type: typing.Optional[GetApiV2TimersIdResponsePreActionsItemType] = None
    params: typing.Optional[GetApiV2TimersIdResponsePreActionsItemParams] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
