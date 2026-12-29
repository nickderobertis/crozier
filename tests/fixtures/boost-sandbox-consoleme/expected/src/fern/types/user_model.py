

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UserModel(UniversalBaseModel):
    email: typing.Optional[str] = None
    extended_info: typing.Optional[typing.Dict[str, typing.Any]] = None
    details_url: typing.Optional[str] = None
    photo_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
