

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .add_action_send_request_config import AddActionSendRequestConfig
from .add_action_send_request_type import AddActionSendRequestType


class AddActionSendRequest(UniversalBaseModel):
    name: str
    type: AddActionSendRequestType
    config: AddActionSendRequestConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
