

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .news_v1news import NewsV1News


class NewsV1ListNewsResponse(UniversalBaseModel):
    news: typing.Optional[typing.List[NewsV1News]] = None
    next_page_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    A token, which can be sent as `page_token` to retrieve the next page.
     If this field is omitted, there are no subsequent pages.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
