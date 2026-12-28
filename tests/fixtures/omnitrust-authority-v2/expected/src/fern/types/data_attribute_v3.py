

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
from .data_attribute_properties import DataAttributeProperties
from .field_mapping import FieldMapping
from .value_source import ValueSource


class DataAttributeV3(UniversalBaseModel):
    """
    Data attribute allows to store and transfer dynamic data. Its content can be edited and send in requests to store.
    """

    uuid_: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="uuid"),
        pydantic.Field(alias="uuid", description="UUID of the Attribute for unique identification"),
    ]
    """
    UUID of the Attribute for unique identification
    """

    name: str = pydantic.Field()
    """
    Name of the Attribute that is used for identification
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional description of the Attribute, should contain helper text on what is expected
    """

    version: int = pydantic.Field()
    """
    Version of the attribute
    """

    content: typing.Optional[typing.List["BaseAttributeContentDtoV3"]] = pydantic.Field(default=None)
    """
    Content of the Attribute
    """

    content_type: typing_extensions.Annotated[
        AttributeContentType,
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="Type of the Content"),
    ]
    """
    Type of the Content
    """

    properties: DataAttributeProperties = pydantic.Field()
    """
    Properties of the Attributes
    """

    constraints: typing.Optional[typing.List[BaseAttributeConstraint]] = pydantic.Field(default=None)
    """
    Optional constraints used for validating the Attribute content
    """

    attribute_callback: typing_extensions.Annotated[
        typing.Optional[AttributeCallback],
        FieldMetadata(alias="attributeCallback"),
        pydantic.Field(
            alias="attributeCallback",
            description="Optional definition of callback for getting the content of the Attribute based on the action",
        ),
    ] = None
    """
    Optional definition of callback for getting the content of the Attribute based on the action
    """

    schema_version: typing_extensions.Annotated[
        AttributeVersion,
        FieldMetadata(alias="schemaVersion"),
        pydantic.Field(alias="schemaVersion", description="Schema version of the Attribute"),
    ]
    """
    Schema version of the Attribute
    """

    field_mapping: typing_extensions.Annotated[
        typing.Optional[FieldMapping],
        FieldMetadata(alias="fieldMapping"),
        pydantic.Field(
            alias="fieldMapping",
            description="Declares which certificate (or other object) fields this attribute's value projects into; presence marks this attribute as a certificate request attribute",
        ),
    ] = None
    """
    Declares which certificate (or other object) fields this attribute's value projects into; presence marks this attribute as a certificate request attribute
    """

    value_source: typing_extensions.Annotated[
        typing.Optional[ValueSource],
        FieldMetadata(alias="valueSource"),
        pydantic.Field(
            alias="valueSource",
            description="Declares how Core resolves the content of this attribute; orthogonal to fieldMapping",
        ),
    ] = None
    """
    Declares how Core resolves the content of this attribute; orthogonal to fieldMapping
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .base_attribute_content_dto_v3 import BaseAttributeContentDtoV3
from .resource_object_content import ResourceObjectContent
from .resource_object_content_data import ResourceObjectContentData
from .resource_simple_content_data import ResourceSimpleContentData
from .response_attribute import ResponseAttribute
from .response_attribute_v3 import ResponseAttributeV3

update_forward_refs(
    DataAttributeV3,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResourceSimpleContentData=ResourceSimpleContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
