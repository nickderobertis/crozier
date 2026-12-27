

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .attribute_content_type import AttributeContentType
from .attribute_type import AttributeType
from .metadata_attribute_properties import MetadataAttributeProperties


class MetadataAttributeV2(UniversalBaseModel):
    """
    Info attribute contains content that is for metadata. Its content can not be edited and is not send in requests to store.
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

    properties: MetadataAttributeProperties = pydantic.Field()
    """
    Properties of the Attributes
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
from .data_attribute_v2 import DataAttributeV2

update_forward_refs(
    MetadataAttributeV2,
    BaseAttributeContentDtoV2=BaseAttributeContentDtoV2,
    CredentialAttributeContentData=CredentialAttributeContentData,
    CredentialAttributeContentV2=CredentialAttributeContentV2,
    DataAttributeV2=DataAttributeV2,
)
