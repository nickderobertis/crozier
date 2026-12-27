

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .attribute_content_type import AttributeContentType


class RequestAttributeV3(UniversalBaseModel):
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

    content_type: typing_extensions.Annotated[
        AttributeContentType,
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="Content Type of the Attribute"),
    ]
    """
    Content Type of the Attribute
    """

    content: typing.Optional[typing.List["BaseAttributeContentDtoV3"]] = None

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
    RequestAttributeV3,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContent=ResourceObjectContent,
    ResourceObjectContentData=ResourceObjectContentData,
    ResourceSimpleContentData=ResourceSimpleContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
