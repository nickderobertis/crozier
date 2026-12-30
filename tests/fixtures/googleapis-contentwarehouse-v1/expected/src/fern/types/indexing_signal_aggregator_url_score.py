

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_signal_aggregator_url_score_eligible_experimental_layer import (
    IndexingSignalAggregatorUrlScoreEligibleExperimentalLayer,
)


class IndexingSignalAggregatorUrlScore(UniversalBaseModel):
    """
    Representation of numeric signal of a url.
    """

    dsac_num_weekly_perf_records: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dsacNumWeeklyPerfRecords"),
        pydantic.Field(
            alias="dsacNumWeeklyPerfRecords",
            description="The number of weekly performance records if the UrlScore is extracted from the DSAC data. It should be used in case a URL is no longer served. As of 2014-10-14, this field is for the evaluation purpose only.",
        ),
    ] = None
    """
    The number of weekly performance records if the UrlScore is extracted from the DSAC data. It should be used in case a URL is no longer served. As of 2014-10-14, this field is for the evaluation purpose only.
    """

    eligible_experimental_layer: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorUrlScoreEligibleExperimentalLayer],
        FieldMetadata(alias="eligibleExperimentalLayer"),
        pydantic.Field(
            alias="eligibleExperimentalLayer",
            description="If this field is set, it indicates the url is eligible to be aggregated to one of the experimental layers.",
        ),
    ] = None
    """
    If this field is set, it indicates the url is eligible to be aggregated to one of the experimental layers.
    """

    first_served_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstServedTimestamp"),
        pydantic.Field(
            alias="firstServedTimestamp",
            description="The timestamp of the first time this document is served anywhere.",
        ),
    ] = None
    """
    The timestamp of the first time this document is served anywhere.
    """

    is_important: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isImportant"),
        pydantic.Field(
            alias="isImportant",
            description="Whether this url has important signal. Used for keeping patterns that match too few URLs but some of them have good clicks.",
        ),
    ] = None
    """
    Whether this url has important signal. Used for keeping patterns that match too few URLs but some of them have good clicks.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    score might be missing if the url does not have signal.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    url might be missing if we can get it from sstable key.
    """

    weight: typing.Optional[float] = pydantic.Field(default=None)
    """
    weight for this url.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
