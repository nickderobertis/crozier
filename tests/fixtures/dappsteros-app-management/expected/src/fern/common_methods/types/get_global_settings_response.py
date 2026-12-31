

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.base_response import BaseResponse
from ...types.global_setting import GlobalSetting


class GetGlobalSettingsResponse(BaseResponse):
    data: typing.Optional[typing.List[GlobalSetting]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
