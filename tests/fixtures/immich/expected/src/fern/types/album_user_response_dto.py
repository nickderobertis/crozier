

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .album_user_role import AlbumUserRole
from .user_response_dto import UserResponseDto


class AlbumUserResponseDto(UniversalBaseModel):
    role: AlbumUserRole
    user: UserResponseDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
