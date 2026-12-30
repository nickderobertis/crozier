

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ParamSpecInfo(UniversalBaseModel):
    choices: typing.Optional[typing.List[typing.Any]] = None
    default: typing.Any
    description: str
    legacy_arg: typing.Optional[typing.Dict[str, str]] = None
    maximum: typing.Optional[float] = None
    minimum: typing.Optional[float] = None
    name: str
    type: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
