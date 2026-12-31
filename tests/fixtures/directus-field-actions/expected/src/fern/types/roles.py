

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class Roles(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the role.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the role.
    """

    icon: typing.Optional[str] = pydantic.Field(default=None)
    """
    The role's icon.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the role.
    """

    parent: typing.Optional["RolesParent"] = pydantic.Field(default=None)
    """
    $t:field_options.directus_roles.parent_note
    """

    children: typing.Optional[typing.List["RolesChildrenItem"]] = pydantic.Field(default=None)
    """
    $t:field_options.directus_roles.children_note
    """

    policies: typing.Optional[typing.Any] = None
    users: typing.Optional[typing.List["RolesUsersItem"]] = None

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
from .roles_children_item import RolesChildrenItem
from .roles_parent import RolesParent
from .roles_users_item import RolesUsersItem
from .users import Users
from .users_avatar import UsersAvatar
from .users_role import UsersRole

update_forward_refs(
    Roles,
    Files=Files,
    FilesModifiedBy=FilesModifiedBy,
    FilesUploadedBy=FilesUploadedBy,
    RolesChildrenItem=RolesChildrenItem,
    RolesParent=RolesParent,
    RolesUsersItem=RolesUsersItem,
    Users=Users,
    UsersAvatar=UsersAvatar,
    UsersRole=UsersRole,
)
