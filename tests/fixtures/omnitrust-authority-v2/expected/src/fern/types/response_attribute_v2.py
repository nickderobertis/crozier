

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .attribute_content_type import AttributeContentType
from .attribute_type import AttributeType


class ResponseAttributeV2(UniversalBaseModel):
    content: typing.Optional[typing.List["BaseAttributeContentDtoV2"]] = None
    uuid_: typing_extensions.Annotated[
        str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid", description="UUID of the Attribute")
    ]
    """
    UUID of the Attribute
    """

    name: str = pydantic.Field()
    """
    Name of the Attribute
    """

    label: str = pydantic.Field()
    """
    Label of the the Attribute
    """

    type: AttributeType = pydantic.Field()
    """
    Type of the Attribute
    """

    content_type: typing_extensions.Annotated[
        AttributeContentType,
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="Content Type of the Attribute"),
    ]
    """
    Content Type of the Attribute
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
    ResponseAttributeV2,
    BaseAttributeContentDtoV2=BaseAttributeContentDtoV2,
    CredentialAttributeContentData=CredentialAttributeContentData,
    CredentialAttributeContentV2=CredentialAttributeContentV2,
    DataAttributeV2=DataAttributeV2,
)
