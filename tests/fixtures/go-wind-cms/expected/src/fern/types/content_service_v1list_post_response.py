

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .content_service_v1post import ContentServiceV1Post


class ContentServiceV1ListPostResponse(UniversalBaseModel):
    """
    回应 - 帖子列表
    """

    items: typing.Optional[typing.List[ContentServiceV1Post]] = None
    total: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
