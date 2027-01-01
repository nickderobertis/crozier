

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .portfolio_analytics_daily_item import PortfolioAnalyticsDailyItem
from .portfolio_analytics_referrers_item import PortfolioAnalyticsReferrersItem


class PortfolioAnalytics(UniversalBaseModel):
    total_views: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalViews"), pydantic.Field(alias="totalViews")
    ] = None
    daily: typing.Optional[typing.List[PortfolioAnalyticsDailyItem]] = None
    referrers: typing.Optional[typing.List[PortfolioAnalyticsReferrersItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
