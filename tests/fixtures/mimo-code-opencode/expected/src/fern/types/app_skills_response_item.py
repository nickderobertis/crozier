

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AppSkillsResponseItem(UniversalBaseModel):
    name: str
    description: str
    aliases: typing.Optional[typing.List[str]] = None
    location: str
    content: str
    disable_model_invocation: typing.Optional[bool] = None
    bundled: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
