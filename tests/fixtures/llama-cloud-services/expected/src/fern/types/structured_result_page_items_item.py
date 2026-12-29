

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class StructuredResultPageItemsItem_Code(UniversalBaseModel):
    type: typing.Literal["code"] = "code"
    b_box: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]], FieldMetadata(alias="bBox"), pydantic.Field(alias="bBox")
    ] = None
    value: str
    language: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StructuredResultPageItemsItem_Heading(UniversalBaseModel):
    type: typing.Literal["heading"] = "heading"
    b_box: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]], FieldMetadata(alias="bBox"), pydantic.Field(alias="bBox")
    ] = None
    level: int
    value: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StructuredResultPageItemsItem_Image(UniversalBaseModel):
    type: typing.Literal["image"] = "image"
    b_box: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]], FieldMetadata(alias="bBox"), pydantic.Field(alias="bBox")
    ] = None
    name: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StructuredResultPageItemsItem_List(UniversalBaseModel):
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


class StructuredResultPageItemsItem_Table(UniversalBaseModel):
    type: typing.Literal["table"] = "table"
    b_box: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]], FieldMetadata(alias="bBox"), pydantic.Field(alias="bBox")
    ] = None
    rows: typing.List[typing.List[str]]
    html: str
    md: str
    csv: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class StructuredResultPageItemsItem_Text(UniversalBaseModel):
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


StructuredResultPageItemsItem = typing_extensions.Annotated[
    typing.Union[
        StructuredResultPageItemsItem_Code,
        StructuredResultPageItemsItem_Heading,
        StructuredResultPageItemsItem_Image,
        StructuredResultPageItemsItem_List,
        StructuredResultPageItemsItem_Table,
        StructuredResultPageItemsItem_Text,
    ],
    pydantic.Field(discriminator="type"),
]
from .list_item_items_item import ListItemItemsItem

update_forward_refs(StructuredResultPageItemsItem_List, ListItemItemsItem=ListItemItemsItem)
