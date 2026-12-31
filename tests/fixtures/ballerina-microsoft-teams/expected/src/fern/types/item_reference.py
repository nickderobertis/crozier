

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .item_reference_sharepoint_ids import ItemReferenceSharepointIds


class ItemReference(UniversalBaseModel):
    path: typing.Optional[str] = pydantic.Field(default=None)
    """
    Percent-encoded path that can be used to navigate to the item. Read-only
    """

    drive_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="driveId"),
        pydantic.Field(
            alias="driveId",
            description="Unique identifier of the drive instance that contains the driveItem. Only returned if the item is located in a drive. Read-only",
        ),
    ] = None
    """
    Unique identifier of the drive instance that contains the driveItem. Only returned if the item is located in a drive. Read-only
    """

    drive_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="driveType"),
        pydantic.Field(
            alias="driveType",
            description="Identifies the type of drive. Only returned if the item is located in a drive. See drive resource for values",
        ),
    ] = None
    """
    Identifies the type of drive. Only returned if the item is located in a drive. See drive resource for values
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the item being referenced. Read-only
    """

    site_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="siteId"),
        pydantic.Field(
            alias="siteId",
            description="For OneDrive for Business and SharePoint, this property represents the ID of the site that contains the parent document library of the driveItem resource or the parent list of the listItem resource. The value is the same as the id property of that site resource. It is an opaque string that consists of three identifiers of the site. For OneDrive, this property is not populated",
        ),
    ] = None
    """
    For OneDrive for Business and SharePoint, this property represents the ID of the site that contains the parent document library of the driveItem resource or the parent list of the listItem resource. The value is the same as the id property of that site resource. It is an opaque string that consists of three identifiers of the site. For OneDrive, this property is not populated
    """

    share_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="shareId"),
        pydantic.Field(
            alias="shareId",
            description="A unique identifier for a shared resource that can be accessed via the Shares API",
        ),
    ] = None
    """
    A unique identifier for a shared resource that can be accessed via the Shares API
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier of the driveItem in the drive or a listItem in a list. Read-only
    """

    sharepoint_ids: typing_extensions.Annotated[
        typing.Optional[ItemReferenceSharepointIds],
        FieldMetadata(alias="sharepointIds"),
        pydantic.Field(
            alias="sharepointIds", description="Returns identifiers useful for SharePoint REST compatibility. Read-only"
        ),
    ] = None
    """
    Returns identifiers useful for SharePoint REST compatibility. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
