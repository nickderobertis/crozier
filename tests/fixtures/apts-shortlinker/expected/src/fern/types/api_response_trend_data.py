

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .api_response_trend_data_data import ApiResponseTrendDataData


class ApiResponseTrendData(UniversalBaseModel):
    code: int
    data: typing.Optional[ApiResponseTrendDataData] = pydantic.Field(default=None)
    """
    点击趋势数据
    """

    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
