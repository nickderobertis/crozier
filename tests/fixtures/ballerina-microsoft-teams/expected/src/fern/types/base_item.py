

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .base_item_created_by import BaseItemCreatedBy
from .base_item_last_modified_by import BaseItemLastModifiedBy
from .base_item_parent_reference import BaseItemParentReference


class BaseItem(UniversalBaseModel):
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

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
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
