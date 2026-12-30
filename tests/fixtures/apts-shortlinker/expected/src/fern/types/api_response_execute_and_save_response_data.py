

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ApiResponseExecuteAndSaveResponseData(UniversalBaseModel):
    """
    执行并保存响应（安全版本，不返回密钥值）
    """

    message: typing.Optional[str] = None
    requires_restart: bool
    success: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
