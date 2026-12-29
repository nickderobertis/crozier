

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class UserInfoResponse(UniversalBaseModel):
    sub: typing.Optional[str] = None
    name: typing.Optional[str] = None
    given_name: typing.Optional[str] = None
    family_name: typing.Optional[str] = None
    preferred_username: typing.Optional[str] = None
    email: typing.Optional[str] = None
    email_verified: typing.Optional[bool] = None
    roles: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
