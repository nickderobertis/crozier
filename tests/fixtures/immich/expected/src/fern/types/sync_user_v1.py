

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_avatar_color import UserAvatarColor


class SyncUserV1(UniversalBaseModel):
    avatar_color: typing_extensions.Annotated[
        typing.Optional[UserAvatarColor], FieldMetadata(alias="avatarColor"), pydantic.Field(alias="avatarColor")
    ] = None
    deleted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deletedAt"),
        pydantic.Field(alias="deletedAt", description="User deleted at"),
    ] = None
    """
    User deleted at
    """

    email: str = pydantic.Field()
    """
    User email
    """

    has_profile_image: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="hasProfileImage"),
        pydantic.Field(alias="hasProfileImage", description="User has profile image"),
    ]
    """
    User has profile image
    """

    id: str = pydantic.Field()
    """
    User ID
    """

    name: str = pydantic.Field()
    """
    User name
    """

    profile_changed_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="profileChangedAt"),
        pydantic.Field(alias="profileChangedAt", description="User profile changed at"),
    ]
    """
    User profile changed at
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
