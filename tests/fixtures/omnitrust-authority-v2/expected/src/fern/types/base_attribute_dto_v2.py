

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .attribute_callback import AttributeCallback
from .attribute_content_type import AttributeContentType
from .base_attribute_constraint import BaseAttributeConstraint
from .custom_attribute_properties import CustomAttributeProperties
from .data_attribute_properties import DataAttributeProperties
from .info_attribute_properties import InfoAttributeProperties
from .metadata_attribute_properties import MetadataAttributeProperties


class BaseAttributeDtoV2_Data(UniversalBaseModel):
    """
    Base Attribute definition
    """

    type: typing.Literal["data"] = "data"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    description: typing.Optional[str] = None
    version: int
    content: typing.Optional[typing.List["BaseAttributeContentDtoV2"]] = None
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeDtoV2_Info(UniversalBaseModel):
    """
    Base Attribute definition
    """

    type: typing.Literal["info"] = "info"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    description: typing.Optional[str] = None
    version: int
    content: typing.List["BaseAttributeContentDtoV2"]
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


class BaseAttributeDtoV2_Group(UniversalBaseModel):
    """
    Base Attribute definition
    """

    type: typing.Literal["group"] = "group"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    description: typing.Optional[str] = None
    version: int
    content: typing.Optional[typing.List["BaseAttributeDtoV2"]] = None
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


class BaseAttributeDtoV2_Meta(UniversalBaseModel):
    """
    Base Attribute definition
    """

    type: typing.Literal["meta"] = "meta"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    description: typing.Optional[str] = None
    version: int
    content: typing.Optional[typing.List["BaseAttributeContentDtoV2"]] = None
    content_type: typing_extensions.Annotated[
        AttributeContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]
    properties: MetadataAttributeProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class BaseAttributeDtoV2_Custom(UniversalBaseModel):
    """
    Base Attribute definition
    """

    type: typing.Literal["custom"] = "custom"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    description: typing.Optional[str] = None
    version: int
    content: typing.Optional[typing.List["BaseAttributeContentDtoV2"]] = None
    content_type: typing_extensions.Annotated[
        AttributeContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]
    properties: CustomAttributeProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


BaseAttributeDtoV2 = typing_extensions.Annotated[
    typing.Union[
        BaseAttributeDtoV2_Data,
        BaseAttributeDtoV2_Info,
        BaseAttributeDtoV2_Group,
        BaseAttributeDtoV2_Meta,
        BaseAttributeDtoV2_Custom,
    ],
    pydantic.Field(discriminator="type"),
]
from .base_attribute_content_dto_v2 import BaseAttributeContentDtoV2
from .credential_attribute_content_data import CredentialAttributeContentData
from .credential_attribute_content_v2 import CredentialAttributeContentV2
from .data_attribute_v2 import DataAttributeV2

update_forward_refs(
    BaseAttributeDtoV2_Data,
    BaseAttributeContentDtoV2=BaseAttributeContentDtoV2,
    CredentialAttributeContentData=CredentialAttributeContentData,
    CredentialAttributeContentV2=CredentialAttributeContentV2,
)
update_forward_refs(
    BaseAttributeDtoV2_Info,
    BaseAttributeContentDtoV2=BaseAttributeContentDtoV2,
    CredentialAttributeContentData=CredentialAttributeContentData,
    CredentialAttributeContentV2=CredentialAttributeContentV2,
    DataAttributeV2=DataAttributeV2,
)
update_forward_refs(BaseAttributeDtoV2_Group, BaseAttributeDtoV2=BaseAttributeDtoV2)
update_forward_refs(
    BaseAttributeDtoV2_Meta,
    BaseAttributeContentDtoV2=BaseAttributeContentDtoV2,
    CredentialAttributeContentData=CredentialAttributeContentData,
    CredentialAttributeContentV2=CredentialAttributeContentV2,
    DataAttributeV2=DataAttributeV2,
)
update_forward_refs(
    BaseAttributeDtoV2_Custom,
    BaseAttributeContentDtoV2=BaseAttributeContentDtoV2,
    CredentialAttributeContentData=CredentialAttributeContentData,
    CredentialAttributeContentV2=CredentialAttributeContentV2,
    DataAttributeV2=DataAttributeV2,
)
