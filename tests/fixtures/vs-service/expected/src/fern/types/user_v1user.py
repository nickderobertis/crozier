

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_v1user_image import UserV1UserImage


class UserV1User(UniversalBaseModel):
    user_id: typing.Optional[str] = None
    user_game_name: typing.Optional[str] = None
    avatar: typing.Optional[UserV1UserImage] = None
    user_name: typing.Optional[str] = None
    previous_nickname: typing.Optional[str] = None
    is_online: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
