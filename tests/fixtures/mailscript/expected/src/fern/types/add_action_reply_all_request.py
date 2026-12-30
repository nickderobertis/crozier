

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .add_action_reply_all_request_config import AddActionReplyAllRequestConfig
from .add_action_reply_all_request_type import AddActionReplyAllRequestType


class AddActionReplyAllRequest(UniversalBaseModel):
    name: str
    type: AddActionReplyAllRequestType
    config: AddActionReplyAllRequestConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
