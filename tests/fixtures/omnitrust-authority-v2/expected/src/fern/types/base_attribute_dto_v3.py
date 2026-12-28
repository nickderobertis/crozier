

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .attribute_callback import AttributeCallback
from .attribute_content_type import AttributeContentType
from .attribute_version import AttributeVersion
from .base_attribute_constraint import BaseAttributeConstraint
from .custom_attribute_properties import CustomAttributeProperties
from .data_attribute_properties import DataAttributeProperties
from .field_mapping import FieldMapping
from .info_attribute_properties import InfoAttributeProperties
from .metadata_attribute_properties import MetadataAttributeProperties
from .value_source import ValueSource


class BaseAttributeDtoV3_Data(UniversalBaseModel):
    """
    Base Attribute definition
    """

    type: typing.Literal["data"] = "data"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    description: typing.Optional[str] = None
    version: int
    content: typing.Optional[typing.List["BaseAttributeContentDtoV3"]] = None
    content_type: typing_extensions.Annotated[
        AttributeContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]
    properties: DataAttributeProperties
    constraints: typing.Optional[typing.List[BaseAttributeConstraint]] = None
    attribute_callback: typing_extensions.Annotated[
        typing.Optional[AttributeCallback],
        FieldMetadata(alias="attributeCallback"),
        pydantic.Field(alias="attributeCallback"),
    ] = None
    schema_version: typing_extensions.Annotated[
        AttributeVersion, FieldMetadata(alias="schemaVersion"), pydantic.Field(alias="schemaVersion")
    ]
    field_mapping: typing_extensions.Annotated[
        typing.Optional[FieldMapping], FieldMetadata(alias="fieldMapping"), pydantic.Field(alias="fieldMapping")
    ] = None
    value_source: typing_extensions.Annotated[
        typing.Optional[ValueSource], FieldMetadata(alias="valueSource"), pydantic.Field(alias="valueSource")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeDtoV3_Info(UniversalBaseModel):
    """
    Base Attribute definition
    """

    type: typing.Literal["info"] = "info"
    schema_version: typing_extensions.Annotated[
        AttributeVersion, FieldMetadata(alias="schemaVersion"), pydantic.Field(alias="schemaVersion")
    ]
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    description: typing.Optional[str] = None
    content: typing.List["BaseAttributeContentDtoV3"]
    version: typing.Optional[int] = None
    content_type: typing_extensions.Annotated[
        AttributeContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]
    properties: InfoAttributeProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeDtoV3_Group(UniversalBaseModel):
    """
    Base Attribute definition
    """

    type: typing.Literal["group"] = "group"
    schema_version: typing_extensions.Annotated[
        AttributeVersion, FieldMetadata(alias="schemaVersion"), pydantic.Field(alias="schemaVersion")
    ]
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    description: typing.Optional[str] = None
    content: typing.Optional[typing.List["BaseAttributeDto"]] = None
    version: typing.Optional[int] = None
    attribute_callback: typing_extensions.Annotated[
        typing.Optional[AttributeCallback],
        FieldMetadata(alias="attributeCallback"),
        pydantic.Field(alias="attributeCallback"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeDtoV3_Meta(UniversalBaseModel):
    """
    Base Attribute definition
    """

    type: typing.Literal["meta"] = "meta"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    description: typing.Optional[str] = None
    version: int
    content: typing.Optional[typing.List["BaseAttributeContentDtoV3"]] = None
    content_type: typing_extensions.Annotated[
        AttributeContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]
    properties: MetadataAttributeProperties
    schema_version: typing_extensions.Annotated[
        AttributeVersion, FieldMetadata(alias="schemaVersion"), pydantic.Field(alias="schemaVersion")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeDtoV3_Custom(UniversalBaseModel):
    """
    Base Attribute definition
    """

    type: typing.Literal["custom"] = "custom"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    description: typing.Optional[str] = None
    version: int
    content: typing.Optional[typing.List["BaseAttributeContentDtoV3"]] = None
    content_type: typing_extensions.Annotated[
        AttributeContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]
    properties: CustomAttributeProperties
    schema_version: typing_extensions.Annotated[
        AttributeVersion, FieldMetadata(alias="schemaVersion"), pydantic.Field(alias="schemaVersion")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


BaseAttributeDtoV3 = typing_extensions.Annotated[
    typing.Union[
        BaseAttributeDtoV3_Data,
        BaseAttributeDtoV3_Info,
        BaseAttributeDtoV3_Group,
        BaseAttributeDtoV3_Meta,
        BaseAttributeDtoV3_Custom,
    ],
    pydantic.Field(discriminator="type"),
]
from .base_attribute_content_dto_v3 import BaseAttributeContentDtoV3
from .resource_object_content import ResourceObjectContent
from .resource_object_content_data import ResourceObjectContentData
from .resource_simple_content_data import ResourceSimpleContentData
from .response_attribute import ResponseAttribute
from .response_attribute_v3 import ResponseAttributeV3
from .base_attribute_dto import BaseAttributeDto

update_forward_refs(
    BaseAttributeDtoV3_Data,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResourceSimpleContentData=ResourceSimpleContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
update_forward_refs(
    BaseAttributeDtoV3_Info,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResourceSimpleContentData=ResourceSimpleContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
update_forward_refs(BaseAttributeDtoV3_Group, BaseAttributeDto=BaseAttributeDto, BaseAttributeDtoV3=BaseAttributeDtoV3)
update_forward_refs(
    BaseAttributeDtoV3_Meta,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResourceSimpleContentData=ResourceSimpleContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
update_forward_refs(
    BaseAttributeDtoV3_Custom,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResourceSimpleContentData=ResourceSimpleContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
