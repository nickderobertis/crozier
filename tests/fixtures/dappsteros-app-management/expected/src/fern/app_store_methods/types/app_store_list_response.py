

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.app_store_metadata import AppStoreMetadata
from ...types.base_response import BaseResponse


class AppStoreListResponse(BaseResponse):
    data: typing.Optional[typing.List[AppStoreMetadata]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
