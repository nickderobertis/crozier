

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .put_api_v2timers_id_request_pre_actions_item_params import PutApiV2TimersIdRequestPreActionsItemParams
from .put_api_v2timers_id_request_pre_actions_item_type import PutApiV2TimersIdRequestPreActionsItemType


class PutApiV2TimersIdRequestPreActionsItem(UniversalBaseModel):
    type: typing.Optional[PutApiV2TimersIdRequestPreActionsItemType] = None
    params: typing.Optional[PutApiV2TimersIdRequestPreActionsItemParams] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
