

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .base_item_created_by import BaseItemCreatedBy
from .base_item_last_modified_by import BaseItemLastModifiedBy
from .base_item_parent_reference import BaseItemParentReference
from .drive_item_audio import DriveItemAudio
from .drive_item_bundle import DriveItemBundle
from .drive_item_deleted import DriveItemDeleted
from .drive_item_file import DriveItemFile
from .drive_item_file_system_info import DriveItemFileSystemInfo
from .drive_item_folder import DriveItemFolder
from .drive_item_image import DriveItemImage
from .drive_item_location import DriveItemLocation
from .drive_item_malware import DriveItemMalware
from .drive_item_package import DriveItemPackage
from .drive_item_pending_operations import DriveItemPendingOperations
from .drive_item_photo import DriveItemPhoto
from .drive_item_publication import DriveItemPublication
from .drive_item_remote_item import DriveItemRemoteItem
from .drive_item_root import DriveItemRoot
from .drive_item_search_result import DriveItemSearchResult
from .drive_item_shared import DriveItemShared
from .drive_item_sharepoint_ids import DriveItemSharepointIds
from .drive_item_special_folder import DriveItemSpecialFolder
from .drive_item_video import DriveItemVideo


class DriveItem(UniversalBaseModel):
    search_result: typing_extensions.Annotated[
        typing.Optional[DriveItemSearchResult],
        FieldMetadata(alias="searchResult"),
        pydantic.Field(
            alias="searchResult", description="Search metadata, if the item is from a search result. Read-only"
        ),
    ] = None
    """
    Search metadata, if the item is from a search result. Read-only
    """

    shared: typing.Optional[DriveItemShared] = pydantic.Field(default=None)
    """
    Indicates that the item was shared with others and provides information about the shared state of the item. Read-only
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    video: typing.Optional[DriveItemVideo] = pydantic.Field(default=None)
    """
    Video metadata, if the item is a video. Read-only
    """

    sharepoint_ids: typing_extensions.Annotated[
        typing.Optional[DriveItemSharepointIds],
        FieldMetadata(alias="sharepointIds"),
        pydantic.Field(
            alias="sharepointIds", description="Returns identifiers useful for SharePoint REST compatibility. Read-only"
        ),
    ] = None
    """
    Returns identifiers useful for SharePoint REST compatibility. Read-only
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    The content stream, if the item represents a file
    """

    file: typing.Optional[DriveItemFile] = pydantic.Field(default=None)
    """
    File metadata, if the item is a file. Read-only
    """

    pending_operations: typing_extensions.Annotated[
        typing.Optional[DriveItemPendingOperations],
        FieldMetadata(alias="pendingOperations"),
        pydantic.Field(
            alias="pendingOperations",
            description="If present, indicates that one or more operations that might affect the state of the driveItem are pending completion. Read-only",
        ),
    ] = None
    """
    If present, indicates that one or more operations that might affect the state of the driveItem are pending completion. Read-only
    """

    publication: typing.Optional[DriveItemPublication] = pydantic.Field(default=None)
    """
    Provides information about the published or checked-out state of an item, in locations that support such actions. This property isn't returned by default. Read-only
    """

    root: typing.Optional[DriveItemRoot] = pydantic.Field(default=None)
    """
    If this property is non-null, it indicates that the driveItem is the top-most driveItem in the drive
    """

    c_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cTag"),
        pydantic.Field(
            alias="cTag",
            description="An eTag for the content of the item. This eTag isn't changed if only the metadata is changed. Note This property isn't returned if the item is a folder. Read-only",
        ),
    ] = None
    """
    An eTag for the content of the item. This eTag isn't changed if only the metadata is changed. Note This property isn't returned if the item is a folder. Read-only
    """

    audio: typing.Optional[DriveItemAudio] = pydantic.Field(default=None)
    """
    Audio metadata, if the item is an audio file. Read-only. Read-only. Only on OneDrive Personal
    """

    bundle: typing.Optional[DriveItemBundle] = pydantic.Field(default=None)
    """
    Bundle metadata, if the item is a bundle. Read-only
    """

    image: typing.Optional[DriveItemImage] = pydantic.Field(default=None)
    """
    Image metadata, if the item is an image. Read-only
    """

    malware: typing.Optional[DriveItemMalware] = pydantic.Field(default=None)
    """
    Malware metadata, if the item was detected to contain malware. Read-only
    """

    package: typing.Optional[DriveItemPackage] = pydantic.Field(default=None)
    """
    If present, indicates that this item is a package instead of a folder or file. Packages are treated like files in some contexts and folders in others. Read-only
    """

    photo: typing.Optional[DriveItemPhoto] = pydantic.Field(default=None)
    """
    Photo metadata, if the item is a photo. Read-only
    """

    web_dav_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webDavUrl"),
        pydantic.Field(alias="webDavUrl", description="WebDAV compatible URL for the item"),
    ] = None
    """
    WebDAV compatible URL for the item
    """

    deleted: typing.Optional[DriveItemDeleted] = pydantic.Field(default=None)
    """
    Information about the deleted state of the item. Read-only
    """

    folder: typing.Optional[DriveItemFolder] = pydantic.Field(default=None)
    """
    Folder metadata, if the item is a folder. Read-only
    """

    size: typing.Optional[int] = pydantic.Field(default=None)
    """
    Size of the item in bytes. Read-only
    """

    remote_item: typing_extensions.Annotated[
        typing.Optional[DriveItemRemoteItem],
        FieldMetadata(alias="remoteItem"),
        pydantic.Field(
            alias="remoteItem",
            description="Remote item data, if the item is shared from a drive other than the one being accessed. Read-only",
        ),
    ] = None
    """
    Remote item data, if the item is shared from a drive other than the one being accessed. Read-only
    """

    location: typing.Optional[DriveItemLocation] = pydantic.Field(default=None)
    """
    Location metadata, if the item has location data. Read-only
    """

    special_folder: typing_extensions.Annotated[
        typing.Optional[DriveItemSpecialFolder],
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
        typing.Optional[DriveItemFileSystemInfo],
        FieldMetadata(alias="fileSystemInfo"),
        pydantic.Field(alias="fileSystemInfo", description="File system information on client. Read-write"),
    ] = None
    """
    File system information on client. Read-write
    """

    parent_reference: typing_extensions.Annotated[
        typing.Optional[BaseItemParentReference],
        FieldMetadata(alias="parentReference"),
        pydantic.Field(alias="parentReference", description="Parent information, if the item has a parent. Read-write"),
    ] = None
    """
    Parent information, if the item has a parent. Read-write
    """

    last_modified_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastModifiedDateTime"),
        pydantic.Field(alias="lastModifiedDateTime", description="Date and time the item was last modified. Read-only"),
    ] = None
    """
    Date and time the item was last modified. Read-only
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[BaseItemCreatedBy],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(
            alias="createdBy",
            description="Identity of the user, device, or application that created the item. Read-only",
        ),
    ] = None
    """
    Identity of the user, device, or application that created the item. Read-only
    """

    web_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webUrl"),
        pydantic.Field(
            alias="webUrl",
            description="URL that either displays the resource in the browser (for Office file formats), or is a direct link to the file (for other formats). Read-only",
        ),
    ] = None
    """
    URL that either displays the resource in the browser (for Office file formats), or is a direct link to the file (for other formats). Read-only
    """

    last_modified_by: typing_extensions.Annotated[
        typing.Optional[BaseItemLastModifiedBy],
        FieldMetadata(alias="lastModifiedBy"),
        pydantic.Field(
            alias="lastModifiedBy",
            description="Identity of the user, device, and application that last modified the item. Read-only",
        ),
    ] = None
    """
    Identity of the user, device, and application that last modified the item. Read-only
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the item. Read-write
    """

    created_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdDateTime"),
        pydantic.Field(alias="createdDateTime", description="Date and time of item creation. Read-only"),
    ] = None
    """
    Date and time of item creation. Read-only
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Provides a user-visible description of the item. Optional
    """

    e_tag: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="eTag"),
        pydantic.Field(alias="eTag", description="ETag for the item. Read-only"),
    ] = None
    """
    ETag for the item. Read-only
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier for an entity. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
