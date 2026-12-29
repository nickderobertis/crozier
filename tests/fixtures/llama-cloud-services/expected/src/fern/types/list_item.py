

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class ListItem(UniversalBaseModel):
    b_box: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]],
        FieldMetadata(alias="bBox"),
        pydantic.Field(alias="bBox", description="Bounding box coordinates [x1, y1, x2, y2]"),
    ] = None
    """
    Bounding box coordinates [x1, y1, x2, y2]
    """

    items: typing.List["ListItemItemsItem"] = pydantic.Field()
    """
    List of nested text or list items
    """

    ordered: bool = pydantic.Field()
    """
    Whether the list is ordered or unordered
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .list_item_items_item import ListItemItemsItem

update_forward_refs(ListItem, ListItemItemsItem=ListItemItemsItem)
