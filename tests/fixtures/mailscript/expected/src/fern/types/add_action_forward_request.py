

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .add_action_forward_request_config import AddActionForwardRequestConfig
from .add_action_forward_request_type import AddActionForwardRequestType


class AddActionForwardRequest(UniversalBaseModel):
    name: str
    type: AddActionForwardRequestType
    config: AddActionForwardRequestConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
