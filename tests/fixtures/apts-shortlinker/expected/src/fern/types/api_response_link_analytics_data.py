

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geo_stats import GeoStats
from .referrer_stats import ReferrerStats
from .trend_data import TrendData


class ApiResponseLinkAnalyticsData(UniversalBaseModel):
    """
    单链接分析数据
    """

    code: str
    geo_distribution: typing.List[GeoStats]
    top_referrers: typing.List[ReferrerStats]
    total_clicks: int
    trend: TrendData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
