

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class ContentServiceV1ListCategoryResponse(UniversalBaseModel):
    """
    回应 - 类别列表
    """

    items: typing.Optional[typing.List["ContentServiceV1Category"]] = None
    total: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .content_service_v1category import ContentServiceV1Category

update_forward_refs(ContentServiceV1ListCategoryResponse, ContentServiceV1Category=ContentServiceV1Category)
