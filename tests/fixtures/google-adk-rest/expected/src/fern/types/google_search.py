

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .interval import Interval
from .phish_block_threshold import PhishBlockThreshold
from .search_types import SearchTypes


class GoogleSearch(UniversalBaseModel):
    """
    GoogleSearch tool type.

    Tool to support Google Search in Model. Powered by Google.
    """

    search_types: typing_extensions.Annotated[
        typing.Optional[SearchTypes],
        FieldMetadata(alias="searchTypes"),
        pydantic.Field(
            alias="searchTypes",
            description="Optional. The set of search types to enable. If not set, web search is enabled by default.",
        ),
    ] = None
    """
    Optional. The set of search types to enable. If not set, web search is enabled by default.
    """

    blocking_confidence: typing_extensions.Annotated[
        typing.Optional[PhishBlockThreshold],
        FieldMetadata(alias="blockingConfidence"),
        pydantic.Field(
            alias="blockingConfidence",
            description="Optional. Sites with confidence level chosen & above this value will be blocked from the search results. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Optional. Sites with confidence level chosen & above this value will be blocked from the search results. This field is not supported in Gemini API.
    """

    exclude_domains: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="excludeDomains"),
        pydantic.Field(
            alias="excludeDomains",
            description='Optional. List of domains to be excluded from the search results. The default limit is 2000 domains. Example: ["amazon.com", "facebook.com"]. This field is not supported in Gemini API.',
        ),
    ] = None
    """
    Optional. List of domains to be excluded from the search results. The default limit is 2000 domains. Example: ["amazon.com", "facebook.com"]. This field is not supported in Gemini API.
    """

    time_range_filter: typing_extensions.Annotated[
        typing.Optional[Interval],
        FieldMetadata(alias="timeRangeFilter"),
        pydantic.Field(
            alias="timeRangeFilter",
            description="Optional. Filter search results to a specific time range. If customers set a start time, they must set an end time (and vice versa). This field is not supported in Vertex AI.",
        ),
    ] = None
    """
    Optional. Filter search results to a specific time range. If customers set a start time, they must set an end time (and vice versa). This field is not supported in Vertex AI.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
