

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApiResponseVecConfigHistoryResponseDataItem(UniversalBaseModel):
    """
    配置历史记录响应
    """

    changed_at: str
    changed_by: typing.Optional[str] = None
    config_key: str
    id: int
    new_value: str
    old_value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
