

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .code_block_attribute_content_data import CodeBlockAttributeContentData
from .file_attribute_content_data import FileAttributeContentData


class BaseAttributeContentDtoV3_Boolean(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["boolean"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "boolean"
    reference: typing.Optional[str] = None
    data: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeContentDtoV3_Codeblock(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["codeblock"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "codeblock"
    reference: typing.Optional[str] = None
    data: CodeBlockAttributeContentData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeContentDtoV3_Date(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["date"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "date"
    reference: typing.Optional[str] = None
    data: dt.date

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeContentDtoV3_Datetime(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["datetime"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "datetime"
    reference: typing.Optional[str] = None
    data: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeContentDtoV3_File(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["file"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "file"
    reference: typing.Optional[str] = None
    data: FileAttributeContentData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeContentDtoV3_Float(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["float"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "float"
    reference: typing.Optional[str] = None
    data: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeContentDtoV3_Integer(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["integer"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "integer"
    reference: typing.Optional[str] = None
    data: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeContentDtoV3_Object(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["object"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "object"
    reference: typing.Optional[str] = None
    data: typing.Any

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeContentDtoV3_String(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["string"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "string"
    reference: typing.Optional[str] = None
    data: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeContentDtoV3_Text(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["text"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "text"
    reference: typing.Optional[str] = None
    data: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeContentDtoV3_Time(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["time"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "time"
    reference: typing.Optional[str] = None
    data: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeContentDtoV3_Resource(UniversalBaseModel):
    """
    Base Attribute Content
    """

    content_type: typing_extensions.Annotated[
        typing.Literal["resource"], FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ] = "resource"
    reference: typing.Optional[str] = None
    data: "ResourceObjectContentData"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


BaseAttributeContentDtoV3 = typing_extensions.Annotated[
    typing.Union[
        BaseAttributeContentDtoV3_Boolean,
        BaseAttributeContentDtoV3_Codeblock,
        BaseAttributeContentDtoV3_Date,
        BaseAttributeContentDtoV3_Datetime,
        BaseAttributeContentDtoV3_File,
        BaseAttributeContentDtoV3_Float,
        BaseAttributeContentDtoV3_Integer,
        BaseAttributeContentDtoV3_Object,
        BaseAttributeContentDtoV3_String,
        BaseAttributeContentDtoV3_Text,
        BaseAttributeContentDtoV3_Time,
        BaseAttributeContentDtoV3_Resource,
    ],
    pydantic.Field(discriminator="content_type"),
]
from .resource_object_content_data import ResourceObjectContentData
from .resource_simple_content_data import ResourceSimpleContentData
from .response_attribute import ResponseAttribute
from .response_attribute_v3 import ResponseAttributeV3

update_forward_refs(
    BaseAttributeContentDtoV3_Resource,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContentData=ResourceObjectContentData,
    ResourceSimpleContentData=ResourceSimpleContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
