

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .category_stats_response import CategoryStatsResponse


class ApiResponseDeviceAnalyticsResponseData(UniversalBaseModel):
    """
    设备分析响应
    """

    bot_percentage: float
    browsers: typing.List[CategoryStatsResponse]
    devices: typing.List[CategoryStatsResponse]
    operating_systems: typing.List[CategoryStatsResponse]
    total_with_ua: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
