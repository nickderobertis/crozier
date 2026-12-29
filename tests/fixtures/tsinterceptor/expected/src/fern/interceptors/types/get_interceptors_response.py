

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.interceptor import Interceptor
from ...types.meta import Meta


class GetInterceptorsResponse(UniversalBaseModel):
    meta: typing.Optional[Meta] = None
    interceptors: typing.Optional[typing.List[Interceptor]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
