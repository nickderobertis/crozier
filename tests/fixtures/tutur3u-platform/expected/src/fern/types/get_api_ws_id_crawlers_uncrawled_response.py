

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .crawler_uncrawled_url import CrawlerUncrawledUrl
from .get_api_ws_id_crawlers_uncrawled_response_pagination import GetApiWsIdCrawlersUncrawledResponsePagination


class GetApiWsIdCrawlersUncrawledResponse(UniversalBaseModel):
    uncrawled_urls: typing_extensions.Annotated[
        typing.List[CrawlerUncrawledUrl], FieldMetadata(alias="uncrawledUrls"), pydantic.Field(alias="uncrawledUrls")
    ]
    grouped_urls: typing_extensions.Annotated[
        typing.Dict[str, typing.List[CrawlerUncrawledUrl]],
        FieldMetadata(alias="groupedUrls"),
        pydantic.Field(alias="groupedUrls"),
    ]
    pagination: GetApiWsIdCrawlersUncrawledResponsePagination

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
