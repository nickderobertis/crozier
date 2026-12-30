

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_status import HealthStatus


class Health(UniversalBaseModel):
    status: HealthStatus
    version: str
    hostname: str
    platform: str
    uptime: float = pydantic.Field()
    """
    Process uptime in seconds.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
