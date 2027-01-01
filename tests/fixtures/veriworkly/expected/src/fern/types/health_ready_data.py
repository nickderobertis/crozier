

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_ready_data_database import HealthReadyDataDatabase
from .health_ready_data_redis import HealthReadyDataRedis
from .health_ready_data_status import HealthReadyDataStatus


class HealthReadyData(UniversalBaseModel):
    """
    Readiness payload. Only `GET /api/v1/health/ready` verifies PostgreSQL and Redis connectivity.
    """

    status: HealthReadyDataStatus
    database: HealthReadyDataDatabase
    redis: HealthReadyDataRedis
    timestamp: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
