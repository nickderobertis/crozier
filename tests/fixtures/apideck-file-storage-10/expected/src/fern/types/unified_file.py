

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .created_at import CreatedAt
from .created_by import CreatedBy
from .custom_mappings import CustomMappings
from .downstream_id import DownstreamId
from .file_size import FileSize
from .file_type import FileType
from .id import Id
from .linked_folder import LinkedFolder
from .owner import Owner
from .unified_file_permissions import UnifiedFilePermissions
from .updated_at import UpdatedAt
from .updated_by import UpdatedBy


class UnifiedFile(UniversalBaseModel):
    created_at: typing.Optional[CreatedAt] = None
    created_by: typing.Optional[CreatedBy] = None
    custom_mappings: typing.Optional[CustomMappings] = None
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional description of the file
    """

    downloadable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the current user can download this file
    """

    downstream_id: typing.Optional[DownstreamId] = None
    export_formats: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The available file formats when exporting this file.
    """

    exportable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the current file is exportable to other file formats. This property is relevant for proprietary file formats such as Google Docs or Dropbox Paper.
    """

    id: typing.Optional[Id] = None
    mime_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The MIME type of the file.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the file
    """

    owner: typing.Optional[Owner] = None
    parent_folders: typing.Optional[typing.List[LinkedFolder]] = pydantic.Field(default=None)
    """
    The parent folders of the file, starting from the root
    """

    parent_folders_complete: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the list of parent folders is complete. Some connectors only return the direct parent of a file
    """

    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    The full path of the file or folder (includes the file name)
    """

    permissions: typing.Optional[UnifiedFilePermissions] = pydantic.Field(default=None)
    """
    Permissions the current user has on this file.
    """

    size: typing.Optional[FileSize] = None
    type: typing.Optional[FileType] = None
    updated_at: typing.Optional[UpdatedAt] = None
    updated_by: typing.Optional[UpdatedBy] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
