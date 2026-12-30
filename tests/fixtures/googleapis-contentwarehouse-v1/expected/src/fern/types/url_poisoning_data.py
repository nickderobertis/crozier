

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UrlPoisoningData(UniversalBaseModel):
    """
    Url poisoning information. This information is sparse: if num_spam_siblings is not populated, none of the following fields will be populated. Next tag: 6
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

    num_spam_siblings: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numSpamSiblings"), pydantic.Field(alias="numSpamSiblings")
    ] = None
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    when it is fetched from the repository. URL of the document for debugging
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
