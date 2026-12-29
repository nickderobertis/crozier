

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class ListItemItemsItem_Text(UniversalBaseModel):
    type: typing.Literal["text"] = "text"
    b_box: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]], FieldMetadata(alias="bBox"), pydantic.Field(alias="bBox")
    ] = None
    value: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ListItemItemsItem_List(UniversalBaseModel):
    type: typing.Literal["list"] = "list"
    b_box: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]], FieldMetadata(alias="bBox"), pydantic.Field(alias="bBox")
    ] = None
    items: typing.List["ListItemItemsItem"]
    ordered: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ListItemItemsItem = typing_extensions.Annotated[
    typing.Union[ListItemItemsItem_Text, ListItemItemsItem_List], pydantic.Field(discriminator="type")
]
update_forward_refs(ListItemItemsItem_List, ListItemItemsItem=ListItemItemsItem)
