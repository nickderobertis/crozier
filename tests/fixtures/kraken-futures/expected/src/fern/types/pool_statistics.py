

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pool_error import PoolError
from .pool_result import PoolResult


class PoolStatistics(UniversalBaseModel):
    result: typing.Optional[PoolResult] = None
    errors: typing.Optional[typing.List[PoolError]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
