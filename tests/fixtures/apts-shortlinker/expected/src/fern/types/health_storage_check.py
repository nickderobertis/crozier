

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_storage_backend import HealthStorageBackend


class HealthStorageCheck(UniversalBaseModel):
    """
    存储健康检查状态
    """

    backend: HealthStorageBackend
    error: typing.Optional[str] = None
    links_count: typing.Optional[int] = None
    status: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
