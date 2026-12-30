

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .add_action_alias_request_config import AddActionAliasRequestConfig
from .add_action_alias_request_type import AddActionAliasRequestType


class AddActionAliasRequest(UniversalBaseModel):
    name: str
    type: AddActionAliasRequestType
    config: AddActionAliasRequestConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
