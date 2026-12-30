

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .item_count_by_status_status_code import ItemCountByStatusStatusCode


class ItemCountByStatus(UniversalBaseModel):
    count: typing.Optional[str] = pydantic.Field(default=None)
    """
    Number of items matching the status code.
    """

    indexed_items_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="indexedItemsCount"),
        pydantic.Field(
            alias="indexedItemsCount",
            description="Number of items matching the status code for which billing is done. This excludes virtual container items from the total count. This count would not be applicable for items with ERROR or NEW_ITEM status code.",
        ),
    ] = None
    """
    Number of items matching the status code for which billing is done. This excludes virtual container items from the total count. This count would not be applicable for items with ERROR or NEW_ITEM status code.
    """

    status_code: typing_extensions.Annotated[
        typing.Optional[ItemCountByStatusStatusCode],
        FieldMetadata(alias="statusCode"),
        pydantic.Field(alias="statusCode", description="Status of the items."),
    ] = None
    """
    Status of the items.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
