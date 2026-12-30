

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_basic_rule import CustomBasicRule


class CustomBasicSettings(UniversalBaseModel):
    rules: typing.Optional[typing.List[CustomBasicRule]] = pydantic.Field(default=None)
    """
    List of rules to check, the message must pass all of them
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
