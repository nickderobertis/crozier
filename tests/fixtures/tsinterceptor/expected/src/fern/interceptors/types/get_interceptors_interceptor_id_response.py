

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.interceptor import Interceptor
from ...types.meta import Meta


class GetInterceptorsInterceptorIdResponse(UniversalBaseModel):
    meta: typing.Optional[Meta] = None
    interceptor: typing.Optional[Interceptor] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
