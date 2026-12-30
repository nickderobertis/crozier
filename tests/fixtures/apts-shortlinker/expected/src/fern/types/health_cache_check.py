

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HealthCacheCheck(UniversalBaseModel):
    """
    缓存健康检查状态
    """

    bloom_filter_enabled: bool
    cache_type: str
    error: typing.Optional[str] = None
    negative_cache_enabled: bool
    status: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
