

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.base_response import BaseResponse
from ...types.compose_app_with_store_info import ComposeAppWithStoreInfo


class MyComposeAppListResponse(BaseResponse):
    data: typing.Optional[typing.Dict[str, ComposeAppWithStoreInfo]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
