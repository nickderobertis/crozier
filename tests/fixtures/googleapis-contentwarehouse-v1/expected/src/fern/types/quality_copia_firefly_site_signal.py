

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityCopiaFireflySiteSignal(UniversalBaseModel):
    """
    Proto message containing site-level signal for search stack. Because firefly_stats.proto depends on "//segindexer:compositedoc_proto", we cannot make perdocdata contain it.
    """

    daily_clicks: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dailyClicks"), pydantic.Field(alias="dailyClicks")
    ] = None
    daily_good_clicks: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dailyGoodClicks"), pydantic.Field(alias="dailyGoodClicks")
    ] = None
    data_time_sec: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dataTimeSec"), pydantic.Field(alias="dataTimeSec")
    ] = None
    first_boosted_time_sec: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="firstBoostedTimeSec"), pydantic.Field(alias="firstBoostedTimeSec")
    ] = None
    impressions_in_boosted_period: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="impressionsInBoostedPeriod"),
        pydantic.Field(alias="impressionsInBoostedPeriod"),
    ] = None
    latest_byline_date_sec: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="latestBylineDateSec"), pydantic.Field(alias="latestBylineDateSec")
    ] = None
    latest_firstseen_sec: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="latestFirstseenSec"), pydantic.Field(alias="latestFirstseenSec")
    ] = None
    num_of_articles8: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="numOfArticles8"), pydantic.Field(alias="numOfArticles8")
    ] = None
    num_of_articles_by_periods: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="numOfArticlesByPeriods"),
        pydantic.Field(
            alias="numOfArticlesByPeriods",
            description="number of articles (lattice article score is 0.8 or more) sliced by 30 days (num_of_articles_by_periods[0] is the newest).",
        ),
    ] = None
    """
    number of articles (lattice article score is 0.8 or more) sliced by 30 days (num_of_articles_by_periods[0] is the newest).
    """

    num_of_gambling_pages: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="numOfGamblingPages"), pydantic.Field(alias="numOfGamblingPages")
    ] = None
    num_of_urls: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="numOfUrls"), pydantic.Field(alias="numOfUrls")
    ] = None
    num_of_urls_by_periods: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="numOfUrlsByPeriods"),
        pydantic.Field(
            alias="numOfUrlsByPeriods",
            description="number of urls sliced by 30 days (num_of_urls_by_periods[0] is the newest).",
        ),
    ] = None
    """
    number of urls sliced by 30 days (num_of_urls_by_periods[0] is the newest).
    """

    recent_imp_for_quota_system: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="recentImpForQuotaSystem"),
        pydantic.Field(alias="recentImpForQuotaSystem"),
    ] = None
    site_fp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="siteFp"),
        pydantic.Field(
            alias="siteFp", description="Hash value of the site. This will be used by our experiment and analysis."
        ),
    ] = None
    """
    Hash value of the site. This will be used by our experiment and analysis.
    """

    total_impressions: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="totalImpressions"), pydantic.Field(alias="totalImpressions")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
