

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_status_status import ServiceStatusStatus


class ServiceStatus(UniversalBaseModel):
    """
    Individual service health status.
    """

    status: ServiceStatusStatus
    latency_ms: typing.Optional[float] = None
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
