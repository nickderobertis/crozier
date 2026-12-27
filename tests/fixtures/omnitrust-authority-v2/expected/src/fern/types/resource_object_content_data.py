

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .certificate_type import CertificateType
from .secret_content import SecretContent


class ResourceObjectContentData_Authorities(UniversalBaseModel):
    resource: typing.Literal["authorities"] = "authorities"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    attributes: typing.Optional[typing.List["ResponseAttribute"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResourceObjectContentData_Entities(UniversalBaseModel):
    resource: typing.Literal["entities"] = "entities"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    attributes: typing.Optional[typing.List["ResponseAttribute"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResourceObjectContentData_Locations(UniversalBaseModel):
    resource: typing.Literal["locations"] = "locations"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    attributes: typing.Optional[typing.List["ResponseAttribute"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResourceObjectContentData_Credentials(UniversalBaseModel):
    resource: typing.Literal["credentials"] = "credentials"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    attributes: typing.Optional[typing.List["ResponseAttribute"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResourceObjectContentData_Certificates(UniversalBaseModel):
    resource: typing.Literal["certificates"] = "certificates"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    certificate_type: typing_extensions.Annotated[
        typing.Optional[CertificateType],
        FieldMetadata(alias="certificateType"),
        pydantic.Field(alias="certificateType"),
    ] = None
    content: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ResourceObjectContentData_Secrets(UniversalBaseModel):
    resource: typing.Literal["secrets"] = "secrets"
    uuid_: typing_extensions.Annotated[str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")]
    name: str
    content: typing.Optional[SecretContent] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ResourceObjectContentData = typing_extensions.Annotated[
    typing.Union[
        ResourceObjectContentData_Authorities,
        ResourceObjectContentData_Entities,
        ResourceObjectContentData_Locations,
        ResourceObjectContentData_Credentials,
        ResourceObjectContentData_Certificates,
        ResourceObjectContentData_Secrets,
    ],
    pydantic.Field(discriminator="resource"),
]
from .base_attribute_content_dto_v3 import BaseAttributeContentDtoV3
from .resource_object_content import ResourceObjectContent
from .response_attribute import ResponseAttribute
from .response_attribute_v3 import ResponseAttributeV3

update_forward_refs(
    ResourceObjectContentData_Authorities,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
update_forward_refs(
    ResourceObjectContentData_Entities,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
update_forward_refs(
    ResourceObjectContentData_Locations,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
update_forward_refs(
    ResourceObjectContentData_Credentials,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
