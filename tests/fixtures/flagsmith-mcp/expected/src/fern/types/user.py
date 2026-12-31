

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_sign_up_type import UserSignUpType


class User(UniversalBaseModel):
    first_name: str
    last_name: str
    sign_up_type: typing.Optional[UserSignUpType] = None
    id: typing.Optional[int] = None
    email: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
