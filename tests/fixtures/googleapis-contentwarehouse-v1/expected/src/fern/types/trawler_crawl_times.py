

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrawlerCrawlTimes(UniversalBaseModel):
    """
    This is similar to CrawlDates group in FetchReplyData, except that 1) it's a message; 2) it's filled in each Redirects hop; and 3) the timestamps are in ms rather than seconds since Unix Epoch.
    """

    not_changed_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="NotChangedTimeMs"),
        pydantic.Field(alias="NotChangedTimeMs", description="fetched from the web. Time when the page was last"),
    ] = None
    """
    fetched from the web. Time when the page was last
    """

    original_crawl_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="OriginalCrawlTimeMs"),
        pydantic.Field(alias="OriginalCrawlTimeMs", description="Time when the page was"),
    ] = None
    """
    Time when the page was
    """

    reuse_time_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ReuseTimeMs"),
        pydantic.Field(
            alias="ReuseTimeMs", description="checked but found to be the same as before. If set, timestamp to indicate"
        ),
    ] = None
    """
    checked but found to be the same as before. If set, timestamp to indicate
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
