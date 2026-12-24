

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .system_health_database import SystemHealthDatabase
from .system_health_embeddings import SystemHealthEmbeddings
from .system_health_qdrant import SystemHealthQdrant


class SystemHealth(UniversalBaseModel):
    database: typing.Optional[SystemHealthDatabase] = None
    qdrant: typing.Optional[SystemHealthQdrant] = None
    embeddings: typing.Optional[SystemHealthEmbeddings] = None
    uptime: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
