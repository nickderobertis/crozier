

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .attribute_callback import AttributeCallback
from .attribute_content_type import AttributeContentType
from .attribute_type import AttributeType
from .base_attribute_constraint import BaseAttributeConstraint
from .data_attribute_properties import DataAttributeProperties


class DataAttributeV2(UniversalBaseModel):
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

    type: AttributeType = pydantic.Field()
    """
    Type of the Attribute
    """

    content: typing.Optional[typing.List["BaseAttributeContentDtoV2"]] = pydantic.Field(default=None)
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

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .base_attribute_content_dto_v2 import BaseAttributeContentDtoV2
from .credential_attribute_content_data import CredentialAttributeContentData
from .credential_attribute_content_v2 import CredentialAttributeContentV2

update_forward_refs(
    DataAttributeV2,
    BaseAttributeContentDtoV2=BaseAttributeContentDtoV2,
    CredentialAttributeContentData=CredentialAttributeContentData,
    CredentialAttributeContentV2=CredentialAttributeContentV2,
)
