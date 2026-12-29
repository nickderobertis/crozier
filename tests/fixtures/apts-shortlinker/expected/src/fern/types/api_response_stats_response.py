

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .api_response_stats_response_data import ApiResponseStatsResponseData


class ApiResponseStatsResponse(UniversalBaseModel):
    code: int
    data: typing.Optional[ApiResponseStatsResponseData] = pydantic.Field(default=None)
    """
    统计信息响应
    """

    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
