

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .api_response_execute_and_save_response_data import ApiResponseExecuteAndSaveResponseData


class ApiResponseExecuteAndSaveResponse(UniversalBaseModel):
    code: int
    data: typing.Optional[ApiResponseExecuteAndSaveResponseData] = pydantic.Field(default=None)
    """
    执行并保存响应（安全版本，不返回密钥值）
    """

    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
