

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_check_response_status import HealthCheckResponseStatus
from .health_check_response_workers_value import HealthCheckResponseWorkersValue


class HealthCheckResponse(UniversalBaseModel):
    status: HealthCheckResponseStatus
    timestamp: dt.datetime = pydantic.Field()
    """
    When this health check was performed
    """

    workers: typing.Dict[str, HealthCheckResponseWorkersValue]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
