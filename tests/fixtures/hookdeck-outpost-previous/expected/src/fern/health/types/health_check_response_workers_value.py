

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_check_response_workers_value_status import HealthCheckResponseWorkersValueStatus


class HealthCheckResponseWorkersValue(UniversalBaseModel):
    status: HealthCheckResponseWorkersValueStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
