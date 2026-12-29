

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .user_avatar_color import UserAvatarColor
from .user_license import UserLicense
from .user_status import UserStatus


class UserAdminResponseDto(UniversalBaseModel):
    avatar_color: typing_extensions.Annotated[
        UserAvatarColor, FieldMetadata(alias="avatarColor"), pydantic.Field(alias="avatarColor")
    ]
    cluster_group_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="clusterGroupId"),
        pydantic.Field(alias="clusterGroupId", description="Cluster group the user is a member of"),
    ]
    """
    Cluster group the user is a member of
    """

    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    deleted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deletedAt"),
        pydantic.Field(alias="deletedAt", description="Deletion date"),
    ] = None
    """
    Deletion date
    """

    email: str = pydantic.Field()
    """
    User email
    """

    id: str = pydantic.Field()
    """
    User ID
    """

    is_admin: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isAdmin"), pydantic.Field(alias="isAdmin", description="Is admin user")
    ]
    """
    Is admin user
    """

    license: typing.Optional[UserLicense] = None
    name: str = pydantic.Field()
    """
    User name
    """

    oauth_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="oauthId"), pydantic.Field(alias="oauthId", description="OAuth ID")
    ]
    """
    OAuth ID
    """

    profile_changed_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="profileChangedAt"),
        pydantic.Field(alias="profileChangedAt", description="Profile change date"),
    ]
    """
    Profile change date
    """

    profile_image_path: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="profileImagePath"),
        pydantic.Field(alias="profileImagePath", description="Profile image path"),
    ]
    """
    Profile image path
    """

    quota_size_in_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="quotaSizeInBytes"),
        pydantic.Field(alias="quotaSizeInBytes", description="Storage quota in bytes"),
    ] = None
    """
    Storage quota in bytes
    """

    quota_usage_in_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="quotaUsageInBytes"),
        pydantic.Field(alias="quotaUsageInBytes", description="Storage usage in bytes"),
    ] = None
    """
    Storage usage in bytes
    """

    should_change_password: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="shouldChangePassword"),
        pydantic.Field(alias="shouldChangePassword", description="Require password change on next login"),
    ]
    """
    Require password change on next login
    """

    status: UserStatus
    storage_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="storageLabel"),
        pydantic.Field(alias="storageLabel", description="Storage label"),
    ] = None
    """
    Storage label
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Last update date")
    ]
    """
    Last update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
