

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .attribute_content_type import AttributeContentType
from .attribute_type import AttributeType


class ResponseAttribute_V2(UniversalBaseModel):
    """
    Response attribute to send attribute content for object
    """

    version: typing.Literal["v2"] = "v2"
    content: typing.Optional[typing.List["BaseAttributeContentDtoV2"]] = None
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    label: str
    type: AttributeType
    content_type: typing_extensions.Annotated[
        AttributeContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResponseAttribute_V3(UniversalBaseModel):
    """
    Response attribute to send attribute content for object
    """

    version: typing.Literal["v3"] = "v3"
    content: typing.Optional[typing.List["BaseAttributeContentDtoV3"]] = None
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    label: str
    type: AttributeType
    content_type: typing_extensions.Annotated[
        AttributeContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ResponseAttribute = typing_extensions.Annotated[
    typing.Union[ResponseAttribute_V2, ResponseAttribute_V3], pydantic.Field(discriminator="version")
]
from .base_attribute_content_dto_v2 import BaseAttributeContentDtoV2
from .credential_attribute_content_data import CredentialAttributeContentData
from .credential_attribute_content_v2 import CredentialAttributeContentV2
from .data_attribute_v2 import DataAttributeV2
from .base_attribute_content_dto_v3 import BaseAttributeContentDtoV3
from .resource_object_content import ResourceObjectContent
from .resource_object_content_data import ResourceObjectContentData
from .resource_simple_content_data import ResourceSimpleContentData

update_forward_refs(
    ResponseAttribute_V2,
    BaseAttributeContentDtoV2=BaseAttributeContentDtoV2,
    CredentialAttributeContentData=CredentialAttributeContentData,
    CredentialAttributeContentV2=CredentialAttributeContentV2,
    DataAttributeV2=DataAttributeV2,
)
update_forward_refs(
    ResponseAttribute_V3,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResourceSimpleContentData=ResourceSimpleContentData,
    ResponseAttribute=ResponseAttribute,
)
