

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_signal_aggregator_adaptive_interval_data import IndexingSignalAggregatorAdaptiveIntervalData


class IndexingSignalAggregatorAgeWeightedCoverageData(UniversalBaseModel):
    """
    Accumulated coverage data for an url using a constant half-life time. Next tag: 28
    """

    average_chance_time: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="averageChanceTime"),
        pydantic.Field(alias="averageChanceTime", description="Weighted averged timestamps of the decayed chances."),
    ] = None
    """
    Weighted averged timestamps of the decayed chances.
    """

    chances: typing.Optional[float] = pydantic.Field(default=None)
    """
    Numbers below are all total in the decayed manner. To get rate of impression/clicks, divide by chances.
    """

    clicks_bad: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="clicksBad"), pydantic.Field(alias="clicksBad")
    ] = None
    clicks_good: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="clicksGood"), pydantic.Field(alias="clicksGood")
    ] = None
    clicks_image: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="clicksImage"), pydantic.Field(alias="clicksImage")
    ] = None
    clicks_total: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="clicksTotal"), pydantic.Field(alias="clicksTotal")
    ] = None
    clicks_unclassified: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="clicksUnclassified"), pydantic.Field(alias="clicksUnclassified")
    ] = None
    coverage_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="coverageTimestamp"),
        pydantic.Field(
            alias="coverageTimestamp", description="Epoch seconds at which this weighted coverage data was calculated."
        ),
    ] = None
    """
    Epoch seconds at which this weighted coverage data was calculated.
    """

    ctr_weighted_impressions: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="ctrWeightedImpressions"),
        pydantic.Field(alias="ctrWeightedImpressions"),
    ] = None
    dwells: typing.Optional[float] = pydantic.Field(default=None)
    """
    Dwells from KnowledgePanel and WebAnswers.
    """

    first_base_coverage_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstBaseCoverageTimestamp"),
        pydantic.Field(
            alias="firstBaseCoverageTimestamp",
            description="Epoch seconds at which this url first gets coverage in BASE.",
        ),
    ] = None
    """
    Epoch seconds at which this url first gets coverage in BASE.
    """

    first_coverage_pagerank_ns: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="firstCoveragePagerankNs"),
        pydantic.Field(
            alias="firstCoveragePagerankNs", description="The pagerank when the url was serving for the first time."
        ),
    ] = None
    """
    The pagerank when the url was serving for the first time.
    """

    first_coverage_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstCoverageTimestamp"),
        pydantic.Field(
            alias="firstCoverageTimestamp", description="Epoch seconds at which this url first gets coverage data."
        ),
    ] = None
    """
    Epoch seconds at which this url first gets coverage data.
    """

    firstseen: typing.Optional[str] = None
    impressions: typing.Optional[float] = None
    interval_data: typing_extensions.Annotated[
        typing.Optional[IndexingSignalAggregatorAdaptiveIntervalData],
        FieldMetadata(alias="intervalData"),
        pydantic.Field(
            alias="intervalData",
            description="Interval Data to track the average time between clicks_total, clicks_good, and ctr_weighted_impression.",
        ),
    ] = None
    """
    Interval Data to track the average time between clicks_total, clicks_good, and ctr_weighted_impression.
    """

    language: typing.Optional[int] = None
    last_dwell_date_in_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastDwellDateInDays"),
        pydantic.Field(
            alias="lastDwellDateInDays",
            description="Indicates the date when this document received the last KnowledgePanel or WebAnswer dwell. Note: The date is identified in terms of number of days since Epoch.",
        ),
    ] = None
    """
    Indicates the date when this document received the last KnowledgePanel or WebAnswer dwell. Note: The date is identified in terms of number of days since Epoch.
    """

    last_good_click_date_in_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastGoodClickDateInDays"),
        pydantic.Field(
            alias="lastGoodClickDateInDays",
            description="Indicates the date when this document received the last good click. Note: The date is identified in terms of number of days since Epoch.",
        ),
    ] = None
    """
    Indicates the date when this document received the last good click. Note: The date is identified in terms of number of days since Epoch.
    """

    last_impression_date_in_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastImpressionDateInDays"),
        pydantic.Field(
            alias="lastImpressionDateInDays",
            description="Indicates the date when this document received the last impression. Note: The date is identified in terms of number of days since Epoch.",
        ),
    ] = None
    """
    Indicates the date when this document received the last impression. Note: The date is identified in terms of number of days since Epoch.
    """

    last_lu_dwell_date_in_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastLuDwellDateInDays"),
        pydantic.Field(
            alias="lastLuDwellDateInDays",
            description="Indicates the date when this document received the last LocalUniversal dwell. Note: The date is identified in terms of number of days since Epoch.",
        ),
    ] = None
    """
    Indicates the date when this document received the last LocalUniversal dwell. Note: The date is identified in terms of number of days since Epoch.
    """

    last_pseudo_impressions_date_in_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastPseudoImpressionsDateInDays"),
        pydantic.Field(
            alias="lastPseudoImpressionsDateInDays",
            description="Indicates the date when this document received the last pseudo-impression. I.e., when it was retrieved as a result but GWS would not show it because of the document's age in the index. Note: The date is identified in terms of number of days since Epoch.",
        ),
    ] = None
    """
    Indicates the date when this document received the last pseudo-impression. I.e., when it was retrieved as a result but GWS would not show it because of the document's age in the index. Note: The date is identified in terms of number of days since Epoch.
    """

    lu_dwells: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="luDwells"),
        pydantic.Field(alias="luDwells", description="Dwells from LocalUniversal."),
    ] = None
    """
    Dwells from LocalUniversal.
    """

    repid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Repid in Alexandria pipeline.
    """

    total_chances: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="totalChances"),
        pydantic.Field(alias="totalChances", description="Total number of chances on this urls (not decayed)."),
    ] = None
    """
    Total number of chances on this urls (not decayed).
    """

    url: typing.Optional[str] = None
    urlfp: typing.Optional[str] = pydantic.Field(default=None)
    """
    Temporary variable, only used during mapreduce.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
