

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApiResponseTrendDataData(UniversalBaseModel):
    """
    点击趋势数据
    """

    labels: typing.List[str] = pydantic.Field()
    """
    时间标签
    """

    values: typing.List[int] = pydantic.Field()
    """
    点击数
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
