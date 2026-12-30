

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .group_by import GroupBy


class AnalyticsQuery(UniversalBaseModel):
    """
    Analytics 查询参数
    """

    end_date: typing.Optional[str] = pydantic.Field(default=None)
    """
    结束日期 (ISO 8601)
    """

    group_by: typing.Optional[GroupBy] = None
    limit: typing.Optional[int] = pydantic.Field(default=None)
    """
    返回数量限制
    """

    start_date: typing.Optional[str] = pydantic.Field(default=None)
    """
    开始日期 (ISO 8601)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
