

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_api_v2timers_request_action_params import PostApiV2TimersRequestActionParams
from .post_api_v2timers_request_action_type import PostApiV2TimersRequestActionType


class PostApiV2TimersRequestAction(UniversalBaseModel):
    type: typing.Optional[PostApiV2TimersRequestActionType] = None
    params: typing.Optional[PostApiV2TimersRequestActionParams] = pydantic.Field(default=None)
    """
    These vary depending on the Timer Type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
