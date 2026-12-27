

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .attribute_content_type import AttributeContentType


class RequestAttribute_V2(UniversalBaseModel):
    """
    Request attribute to send attribute content for object
    """

    version: typing.Literal["v2"] = "v2"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    content_type: typing_extensions.Annotated[
        AttributeContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]
    content: typing.Optional[typing.List["BaseAttributeContentDtoV2"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RequestAttribute_V3(UniversalBaseModel):
    """
    Request attribute to send attribute content for object
    """

    version: typing.Literal["v3"] = "v3"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    content_type: typing_extensions.Annotated[
        AttributeContentType, FieldMetadata(alias="contentType"), pydantic.Field(alias="contentType")
    ]
    content: typing.Optional[typing.List["BaseAttributeContentDtoV3"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


RequestAttribute = typing_extensions.Annotated[
    typing.Union[RequestAttribute_V2, RequestAttribute_V3], pydantic.Field(discriminator="version")
]
from .base_attribute_content_dto_v2 import BaseAttributeContentDtoV2
from .credential_attribute_content_data import CredentialAttributeContentData
from .credential_attribute_content_v2 import CredentialAttributeContentV2
from .data_attribute_v2 import DataAttributeV2
from .base_attribute_content_dto_v3 import BaseAttributeContentDtoV3
from .resource_object_content import ResourceObjectContent
from .resource_object_content_data import ResourceObjectContentData
from .resource_simple_content_data import ResourceSimpleContentData
from .response_attribute import ResponseAttribute
from .response_attribute_v3 import ResponseAttributeV3

update_forward_refs(
    RequestAttribute_V2,
    BaseAttributeContentDtoV2=BaseAttributeContentDtoV2,
    CredentialAttributeContentData=CredentialAttributeContentData,
    CredentialAttributeContentV2=CredentialAttributeContentV2,
    DataAttributeV2=DataAttributeV2,
)
update_forward_refs(
    RequestAttribute_V3,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResourceSimpleContentData=ResourceSimpleContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
