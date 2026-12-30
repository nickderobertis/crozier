

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .content_service_v1search_post_hit import ContentServiceV1SearchPostHit


class ContentServiceV1SearchPostsResponse(UniversalBaseModel):
    """
    回应 - 帖子搜索

     仅返回最小字段集：post_id / language / title。
     不含 content / tenant_id / status——这些字段不向前台暴露。
    """

    items: typing.Optional[typing.List[ContentServiceV1SearchPostHit]] = None
    total: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
