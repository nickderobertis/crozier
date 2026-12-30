

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .api_response_config_action_response_data import ApiResponseConfigActionResponseData


class ApiResponseConfigActionResponse(UniversalBaseModel):
    code: int
    data: typing.Optional[ApiResponseConfigActionResponseData] = pydantic.Field(default=None)
    """
    配置 action 执行响应
    """

    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
