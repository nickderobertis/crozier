

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .files_folder import FilesFolder


class Files(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the file.
    """

    storage: typing.Optional[str] = pydantic.Field(default=None)
    """
    Where the file is stored. Either `local` for the local filesystem or the name of the storage adapter (for example `s3`).
    """

    filename_disk: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the file on disk. By default, Directus uses a random hash for the filename.
    """

    filename_download: typing.Optional[str] = pydantic.Field(default=None)
    """
    How you want to the file to be named when it's being downloaded.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title for the file. Is extracted from the filename on upload, but can be edited by the user.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    MIME type of the file.
    """

    folder: typing.Optional[FilesFolder] = pydantic.Field(default=None)
    """
    Virtual folder where this file resides in.
    """

    uploaded_by: typing.Optional["FilesUploadedBy"] = pydantic.Field(default=None)
    """
    Who uploaded the file.
    """

    created_on: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the file was created.
    """

    modified_by: typing.Optional["FilesModifiedBy"] = None
    modified_on: typing.Optional[dt.datetime] = None
    charset: typing.Optional[str] = pydantic.Field(default=None)
    """
    Character set of the file.
    """

    filesize: typing.Optional[int] = pydantic.Field(default=None)
    """
    Size of the file in bytes.
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    Width of the file in pixels. Only applies to images.
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    Height of the file in pixels. Only applies to images.
    """

    duration: typing.Optional[int] = pydantic.Field(default=None)
    """
    Duration of the file in seconds. Only applies to audio and video.
    """

    embed: typing.Optional[str] = pydantic.Field(default=None)
    """
    Where the file was embedded from.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description for the file.
    """

    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    Where the file was created. Is automatically populated based on Exif data for images.
    """

    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Tags for the file. Is automatically populated based on Exif data for images.
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    IPTC, Exif, and ICC metadata extracted from file
    """

    focal_point_x: typing.Optional[int] = None
    focal_point_y: typing.Optional[int] = None
    tus_id: typing.Optional[str] = None
    tus_data: typing.Optional[typing.Any] = None
    uploaded_on: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When the file was last uploaded/replaced.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .files_modified_by import FilesModifiedBy
from .files_uploaded_by import FilesUploadedBy
from .roles import Roles
from .roles_children_item import RolesChildrenItem
from .roles_parent import RolesParent
from .roles_users_item import RolesUsersItem
from .users import Users
from .users_avatar import UsersAvatar
from .users_role import UsersRole

update_forward_refs(
    Files,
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
