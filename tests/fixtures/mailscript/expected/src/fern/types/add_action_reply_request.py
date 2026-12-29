

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .add_action_reply_request_config import AddActionReplyRequestConfig
from .add_action_reply_request_type import AddActionReplyRequestType


class AddActionReplyRequest(UniversalBaseModel):
    name: str
    type: AddActionReplyRequestType
    config: AddActionReplyRequestConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
