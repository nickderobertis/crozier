

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class ContentServiceV1ListPageResponse(UniversalBaseModel):
    """
    回应 - 页面列表
    """

    items: typing.Optional[typing.List["ContentServiceV1Page"]] = None
    total: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .content_service_v1page import ContentServiceV1Page

update_forward_refs(ContentServiceV1ListPageResponse, ContentServiceV1Page=ContentServiceV1Page)
