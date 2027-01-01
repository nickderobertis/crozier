

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .remote_item_created_by import RemoteItemCreatedBy
from .remote_item_file import RemoteItemFile
from .remote_item_file_system_info import RemoteItemFileSystemInfo
from .remote_item_folder import RemoteItemFolder
from .remote_item_image import RemoteItemImage
from .remote_item_last_modified_by import RemoteItemLastModifiedBy
from .remote_item_package import RemoteItemPackage
from .remote_item_parent_reference import RemoteItemParentReference
from .remote_item_shared import RemoteItemShared
from .remote_item_sharepoint_ids import RemoteItemSharepointIds
from .remote_item_special_folder import RemoteItemSpecialFolder
from .remote_item_video import RemoteItemVideo


class RemoteItem(UniversalBaseModel):
    image: typing.Optional[RemoteItemImage] = pydantic.Field(default=None)
    """
    Image metadata, if the item is an image. Read-only
    """

    shared: typing.Optional[RemoteItemShared] = pydantic.Field(default=None)
    """
    Indicates that the item has been shared with others and provides information about the shared state of the item. Read-only
    """

    last_modified_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastModifiedDateTime"),
        pydantic.Field(alias="lastModifiedDateTime", description="Date and time the item was last modified. Read-only"),
    ] = None
    """
    Date and time the item was last modified. Read-only
    """

    package: typing.Optional[RemoteItemPackage] = pydantic.Field(default=None)
    """
    If present, indicates that this item is a package instead of a folder or file. Packages are treated like files in some contexts and folders in others. Read-only
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    last_modified_by: typing_extensions.Annotated[
        typing.Optional[RemoteItemLastModifiedBy],
        FieldMetadata(alias="lastModifiedBy"),
        pydantic.Field(
            alias="lastModifiedBy",
            description="Identity of the user, device, and application which last modified the item. Read-only",
        ),
    ] = None
    """
    Identity of the user, device, and application which last modified the item. Read-only
    """

    created_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdDateTime"),
        pydantic.Field(alias="createdDateTime", description="Date and time of item creation. Read-only"),
    ] = None
    """
    Date and time of item creation. Read-only
    """

    web_dav_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webDavUrl"),
        pydantic.Field(alias="webDavUrl", description="DAV compatible URL for the item"),
    ] = None
    """
    DAV compatible URL for the item
    """

    video: typing.Optional[RemoteItemVideo] = pydantic.Field(default=None)
    """
    Video metadata, if the item is a video. Read-only
    """

    sharepoint_ids: typing_extensions.Annotated[
        typing.Optional[RemoteItemSharepointIds],
        FieldMetadata(alias="sharepointIds"),
        pydantic.Field(
            alias="sharepointIds",
            description="Provides interop between items in OneDrive for Business and SharePoint with the full set of item identifiers. Read-only",
        ),
    ] = None
    """
    Provides interop between items in OneDrive for Business and SharePoint with the full set of item identifiers. Read-only
    """

    parent_reference: typing_extensions.Annotated[
        typing.Optional[RemoteItemParentReference],
        FieldMetadata(alias="parentReference"),
        pydantic.Field(alias="parentReference", description="Properties of the parent of the remote item. Read-only"),
    ] = None
    """
    Properties of the parent of the remote item. Read-only
    """

    file: typing.Optional[RemoteItemFile] = pydantic.Field(default=None)
    """
    Indicates that the remote item is a file. Read-only
    """

    folder: typing.Optional[RemoteItemFolder] = pydantic.Field(default=None)
    """
    Indicates that the remote item is a folder. Read-only
    """

    size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Size of the remote item. Read-only
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[RemoteItemCreatedBy],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(
            alias="createdBy",
            description="Identity of the user, device, and application which created the item. Read-only",
        ),
    ] = None
    """
    Identity of the user, device, and application which created the item. Read-only
    """

    web_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webUrl"),
        pydantic.Field(alias="webUrl", description="URL that displays the resource in the browser. Read-only"),
    ] = None
    """
    URL that displays the resource in the browser. Read-only
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. Filename of the remote item. Read-only
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the remote item in its drive. Read-only
    """

    special_folder: typing_extensions.Annotated[
        typing.Optional[RemoteItemSpecialFolder],
        FieldMetadata(alias="specialFolder"),
        pydantic.Field(
            alias="specialFolder",
            description="If the current item is also available as a special folder, this facet is returned. Read-only",
        ),
    ] = None
    """
    If the current item is also available as a special folder, this facet is returned. Read-only
    """

    file_system_info: typing_extensions.Annotated[
        typing.Optional[RemoteItemFileSystemInfo],
        FieldMetadata(alias="fileSystemInfo"),
        pydantic.Field(
            alias="fileSystemInfo",
            description="Information about the remote item from the local file system. Read-only",
        ),
    ] = None
    """
    Information about the remote item from the local file system. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
