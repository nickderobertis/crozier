

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SharepointIds(UniversalBaseModel):
    list_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="listId"),
        pydantic.Field(alias="listId", description="The unique identifier (guid) for the item's list in SharePoint"),
    ] = None
    """
    The unique identifier (guid) for the item's list in SharePoint
    """

    list_item_unique_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="listItemUniqueId"),
        pydantic.Field(
            alias="listItemUniqueId",
            description="The unique identifier (guid) for the item within OneDrive for Business or a SharePoint site",
        ),
    ] = None
    """
    The unique identifier (guid) for the item within OneDrive for Business or a SharePoint site
    """

    site_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="siteUrl"),
        pydantic.Field(alias="siteUrl", description="The SharePoint URL for the site that contains the item"),
    ] = None
    """
    The SharePoint URL for the site that contains the item
    """

    web_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webId"),
        pydantic.Field(alias="webId", description="The unique identifier (guid) for the item's site (SPWeb)"),
    ] = None
    """
    The unique identifier (guid) for the item's site (SPWeb)
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    list_item_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="listItemId"),
        pydantic.Field(alias="listItemId", description="An integer identifier for the item within the containing list"),
    ] = None
    """
    An integer identifier for the item within the containing list
    """

    tenant_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tenantId"),
        pydantic.Field(alias="tenantId", description="The unique identifier (guid) for the tenancy"),
    ] = None
    """
    The unique identifier (guid) for the tenancy
    """

    site_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="siteId"),
        pydantic.Field(
            alias="siteId", description="The unique identifier (guid) for the item's site collection (SPSite)"
        ),
    ] = None
    """
    The unique identifier (guid) for the item's site collection (SPSite)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
