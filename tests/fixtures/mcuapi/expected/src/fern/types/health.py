

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_database import HealthDatabase
from .health_status import HealthStatus


class Health(UniversalBaseModel):
    status: typing.Optional[HealthStatus] = None
    version: typing.Optional[str] = None
    uptime: typing.Optional[int] = pydantic.Field(default=None)
    """
    Process uptime in seconds
    """

    database: typing.Optional[HealthDatabase] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
