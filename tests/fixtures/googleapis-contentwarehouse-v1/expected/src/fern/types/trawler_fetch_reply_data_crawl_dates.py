

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrawlerFetchReplyDataCrawlDates(UniversalBaseModel):
    """
    Reuse information returned if UrlState == CRAWLED, specifying when we may have reused from cache. See also ReuseInfo below. NOTE: Please use the CrawlTimes below. CrawlDates is deprecated. use CrawlTimes instead!
    """

    not_changed_date: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="NotChangedDate"),
        pydantic.Field(alias="NotChangedDate", description="fetched from the web. Timestamp indicates when"),
    ] = None
    """
    fetched from the web. Timestamp indicates when
    """

    original_crawl_date: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="OriginalCrawlDate"),
        pydantic.Field(alias="OriginalCrawlDate", description="Timestamp when the page was"),
    ] = None
    """
    Timestamp when the page was
    """

    reuse_date: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ReuseDate"),
        pydantic.Field(
            alias="ReuseDate",
            description="the page was last checked but found to be the same as before. If set, timestamp to indicate",
        ),
    ] = None
    """
    the page was last checked but found to be the same as before. If set, timestamp to indicate
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
