

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .value_type import ValueType


class ApiResponseVecConfigItemResponseDataItem(UniversalBaseModel):
    """
    配置项响应
    """

    is_sensitive: bool
    key: str
    requires_restart: bool
    updated_at: str
    value: str
    value_type: ValueType = pydantic.Field()
    """
    值类型
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
