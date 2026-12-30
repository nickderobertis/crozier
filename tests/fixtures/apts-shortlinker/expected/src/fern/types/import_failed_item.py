

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ImportFailedItem(UniversalBaseModel):
    """
    导入失败项
    """

    code: str
    error: str
    error_code: typing.Optional[int] = None
    row: typing.Optional[int] = pydantic.Field(default=None)
    """
    CSV 行号（1-based），None 表示行号未知（如 service 层返回的冲突项无法反查行号）
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
