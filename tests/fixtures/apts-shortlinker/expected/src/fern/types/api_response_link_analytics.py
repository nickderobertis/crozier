

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .api_response_link_analytics_data import ApiResponseLinkAnalyticsData


class ApiResponseLinkAnalytics(UniversalBaseModel):
    code: int
    data: typing.Optional[ApiResponseLinkAnalyticsData] = pydantic.Field(default=None)
    """
    单链接分析数据
    """

    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
