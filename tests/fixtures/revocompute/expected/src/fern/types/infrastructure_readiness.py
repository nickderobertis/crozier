

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .infrastructure_component import InfrastructureComponent
from .infrastructure_readiness_status import InfrastructureReadinessStatus
from .infrastructure_summary import InfrastructureSummary


class InfrastructureReadiness(UniversalBaseModel):
    status: InfrastructureReadinessStatus
    checked_at: dt.datetime
    stale: bool
    summary: typing.Dict[str, InfrastructureSummary]
    components: typing.Optional[typing.List[InfrastructureComponent]] = pydantic.Field(default=None)
    """
    Admin-only component evidence.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
