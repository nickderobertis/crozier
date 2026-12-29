

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .item_acl import ItemAcl
from .item_content import ItemContent
from .item_item_type import ItemItemType
from .item_metadata import ItemMetadata
from .item_status import ItemStatus
from .item_structured_data import ItemStructuredData


class Item(UniversalBaseModel):
    """
    Represents a single object that is an item in the search index, such as a file, folder, or a database record.
    """

    acl: typing.Optional[ItemAcl] = pydantic.Field(default=None)
    """
    Access control list for this item.
    """

    content: typing.Optional[ItemContent] = pydantic.Field(default=None)
    """
    Item content to be indexed and made text searchable.
    """

    item_type: typing_extensions.Annotated[
        typing.Optional[ItemItemType],
        FieldMetadata(alias="itemType"),
        pydantic.Field(alias="itemType", description="The type for this item."),
    ] = None
    """
    The type for this item.
    """

    metadata: typing.Optional[ItemMetadata] = pydantic.Field(default=None)
    """
    The metadata information.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the Item. Format: datasources/{source_id}/items/{item_id} This is a required field. The maximum length is 1536 characters.
    """

    payload: typing.Optional[str] = pydantic.Field(default=None)
    """
    Additional state connector can store for this item. The maximum length is 10000 bytes.
    """

    queue: typing.Optional[str] = pydantic.Field(default=None)
    """
    Queue this item belongs to. The maximum length is 100 characters.
    """

    status: typing.Optional[ItemStatus] = pydantic.Field(default=None)
    """
    Status of the item. Output only field.
    """

    structured_data: typing_extensions.Annotated[
        typing.Optional[ItemStructuredData],
        FieldMetadata(alias="structuredData"),
        pydantic.Field(
            alias="structuredData",
            description="The structured data for the item that should conform to a registered object definition in the schema for the data source.",
        ),
    ] = None
    """
    The structured data for the item that should conform to a registered object definition in the schema for the data source.
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required. The indexing system stores the version from the datasource as a byte string and compares the Item version in the index to the version of the queued Item using lexical ordering. Cloud Search Indexing won't index or delete any queued item with a version value that is less than or equal to the version of the currently indexed item. The maximum length for this field is 1024 bytes. For information on how item version affects the deletion process, refer to [Handle revisions after manual deletes](https://developers.google.com/cloud-search/docs/guides/operations).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Item)
