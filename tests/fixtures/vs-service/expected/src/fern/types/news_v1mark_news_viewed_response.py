

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .news_v1mark_news_viewed_response_view_count import NewsV1MarkNewsViewedResponseViewCount


class NewsV1MarkNewsViewedResponse(UniversalBaseModel):
    view_count: typing.Optional[NewsV1MarkNewsViewedResponseViewCount] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
