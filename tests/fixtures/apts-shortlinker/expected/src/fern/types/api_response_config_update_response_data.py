

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApiResponseConfigUpdateResponseData(UniversalBaseModel):
    """
    配置更新响应
    """

    is_sensitive: bool
    key: str
    message: typing.Optional[str] = None
    requires_restart: bool
    value: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
