

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_response_status import HealthResponseStatus
from .service_status import ServiceStatus


class HealthResponse(UniversalBaseModel):
    """
    Health check response with detailed service statuses.
    """

    status: HealthResponseStatus
    version: typing.Optional[str] = None
    services: typing.Dict[str, ServiceStatus]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
