

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_api_v2timers_request_pre_actions_item_params import PostApiV2TimersRequestPreActionsItemParams
from .post_api_v2timers_request_pre_actions_item_type import PostApiV2TimersRequestPreActionsItemType


class PostApiV2TimersRequestPreActionsItem(UniversalBaseModel):
    type: typing.Optional[PostApiV2TimersRequestPreActionsItemType] = None
    params: typing.Optional[PostApiV2TimersRequestPreActionsItemParams] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
