

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .add_action_sms_request_config import AddActionSmsRequestConfig
from .add_action_sms_request_type import AddActionSmsRequestType


class AddActionSmsRequest(UniversalBaseModel):
    name: str
    type: AddActionSmsRequestType
    config: AddActionSmsRequestConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
