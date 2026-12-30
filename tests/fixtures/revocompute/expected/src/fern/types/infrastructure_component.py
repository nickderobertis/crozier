

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .infrastructure_component_capacity import InfrastructureComponentCapacity
from .infrastructure_component_component import InfrastructureComponentComponent
from .infrastructure_component_status import InfrastructureComponentStatus


class InfrastructureComponent(UniversalBaseModel):
    component: InfrastructureComponentComponent
    status: InfrastructureComponentStatus
    reason_code: str
    message: str
    checked_at: dt.datetime
    last_attempted_at: typing.Optional[dt.datetime] = None
    duration_ms: int
    failure_count: int
    next_action: typing.Optional[str] = None
    capacity: typing.Optional[InfrastructureComponentCapacity] = None
    stale: bool
    probe_error_code: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
