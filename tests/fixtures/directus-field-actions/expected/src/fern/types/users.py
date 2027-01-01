

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .users_status import UsersStatus


class Users(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the user.
    """

    first_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    First name of the user.
    """

    last_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Last name of the user.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique email address for the user.
    """

    password: typing.Optional[str] = pydantic.Field(default=None)
    """
    Password of the user.
    """

    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user's location.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user's title.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user's description.
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The user's tags.
    """

    avatar: typing.Optional["UsersAvatar"] = pydantic.Field(default=None)
    """
    The user's avatar.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user's language used in Directus.
    """

    tfa_secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    The 2FA secret string that's used to generate one time passwords.
    """

    status: typing.Optional[UsersStatus] = pydantic.Field(default=None)
    """
    Status of the user.
    """

    role: typing.Optional["UsersRole"] = pydantic.Field(default=None)
    """
    Unique identifier of the role of this user.
    """

    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    Static token for the user.
    """

    last_access: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When this user used the API last.
    """

    last_page: typing.Optional[str] = pydantic.Field(default=None)
    """
    Last page that the user was on.
    """

    provider: typing.Optional[str] = None
    external_identifier: typing.Optional[str] = None
    auth_data: typing.Optional[typing.Any] = None
    email_notifications: typing.Optional[bool] = None
    appearance: typing.Optional[str] = None
    theme_dark: typing.Optional[str] = None
    theme_light: typing.Optional[str] = None
    theme_light_overrides: typing.Optional[typing.Any] = None
    theme_dark_overrides: typing.Optional[typing.Any] = None
    text_direction: typing.Optional[str] = None
    policies: typing.Optional[typing.Any] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .files import Files
from .files_modified_by import FilesModifiedBy
from .files_uploaded_by import FilesUploadedBy
from .roles import Roles
from .roles_children_item import RolesChildrenItem
from .roles_parent import RolesParent
from .roles_users_item import RolesUsersItem
from .users_avatar import UsersAvatar
from .users_role import UsersRole

update_forward_refs(
    Users,
    Files=Files,
    FilesModifiedBy=FilesModifiedBy,
    FilesUploadedBy=FilesUploadedBy,
    Roles=Roles,
    RolesChildrenItem=RolesChildrenItem,
    RolesParent=RolesParent,
    RolesUsersItem=RolesUsersItem,
    UsersAvatar=UsersAvatar,
    UsersRole=UsersRole,
)
