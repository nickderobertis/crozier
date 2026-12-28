

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class ResourceObjectContent(UniversalBaseModel):
    """
    Resource object attribute content carrying resource object data
    """

    reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    Content Reference
    """

    data: "ResourceObjectContentData" = pydantic.Field()
    """
    Resource Object content data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .base_attribute_content_dto_v3 import BaseAttributeContentDtoV3
from .resource_object_content_data import ResourceObjectContentData
from .resource_simple_content_data import ResourceSimpleContentData
from .response_attribute import ResponseAttribute
from .response_attribute_v3 import ResponseAttributeV3

update_forward_refs(
    ResourceObjectContent,
    BaseAttributeContentDtoV3=BaseAttributeContentDtoV3,
    ResourceObjectContentData=ResourceObjectContentData,
    ResourceSimpleContentData=ResourceSimpleContentData,
    ResponseAttribute=ResponseAttribute,
    ResponseAttributeV3=ResponseAttributeV3,
)
