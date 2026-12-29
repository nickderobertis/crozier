

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_avatar_color import UserAvatarColor


class SyncAuthUserV2(UniversalBaseModel):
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

    is_admin: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isAdmin"), pydantic.Field(alias="isAdmin", description="User is admin")
    ]
    """
    User is admin
    """

    name: str = pydantic.Field()
    """
    User name
    """

    oauth_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="oauthId"),
        pydantic.Field(alias="oauthId", description="User OAuth ID"),
    ] = None
    """
    User OAuth ID
    """

    pin_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="pinCode"),
        pydantic.Field(alias="pinCode", description="User pin code"),
    ] = None
    """
    User pin code
    """

    profile_changed_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="profileChangedAt"),
        pydantic.Field(alias="profileChangedAt", description="User profile changed at"),
    ]
    """
    User profile changed at
    """

    quota_size_in_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="quotaSizeInBytes"),
        pydantic.Field(alias="quotaSizeInBytes", description="Quota size in bytes"),
    ] = None
    """
    Quota size in bytes
    """

    quota_usage_in_bytes: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="quotaUsageInBytes"),
        pydantic.Field(alias="quotaUsageInBytes", description="Quota usage in bytes"),
    ]
    """
    Quota usage in bytes
    """

    storage_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="storageLabel"),
        pydantic.Field(alias="storageLabel", description="User storage label"),
    ] = None
    """
    User storage label
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
