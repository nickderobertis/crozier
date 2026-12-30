

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_cache_check import HealthCacheCheck
from .health_storage_check import HealthStorageCheck


class HealthChecks(UniversalBaseModel):
    """
    健康检查项容器
    """

    cache: typing.Optional[HealthCacheCheck] = None
    storage: HealthStorageCheck

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
