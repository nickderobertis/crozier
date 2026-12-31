

from __future__ import annotations

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ...types.x_metadata import XMetadata


class UpdateFilesResponse(UniversalBaseModel):
    data: typing.Optional[typing.List["Files"]] = None
    meta: typing.Optional[XMetadata] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from ...types.files import Files
from ...types.files_modified_by import FilesModifiedBy
from ...types.files_uploaded_by import FilesUploadedBy
from ...types.roles import Roles
from ...types.roles_children_item import RolesChildrenItem
from ...types.roles_parent import RolesParent
from ...types.roles_users_item import RolesUsersItem
from ...types.users import Users
from ...types.users_avatar import UsersAvatar
from ...types.users_role import UsersRole

update_forward_refs(
    UpdateFilesResponse,
    Files=Files,
    FilesModifiedBy=FilesModifiedBy,
    FilesUploadedBy=FilesUploadedBy,
    Roles=Roles,
    RolesChildrenItem=RolesChildrenItem,
    RolesParent=RolesParent,
    RolesUsersItem=RolesUsersItem,
    Users=Users,
    UsersAvatar=UsersAvatar,
    UsersRole=UsersRole,
)
