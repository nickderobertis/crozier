

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_checks import HealthChecks


class HealthResponse(UniversalBaseModel):
    """
    健康检查响应
    """

    checks: HealthChecks
    response_time_ms: int
    status: str
    timestamp: str
    uptime: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
