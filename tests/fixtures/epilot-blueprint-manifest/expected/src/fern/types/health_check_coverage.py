

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_check_coverage_check_id import HealthCheckCoverageCheckId
from .health_check_coverage_scope import HealthCheckCoverageScope
from .health_check_coverage_status import HealthCheckCoverageStatus


class HealthCheckCoverage(UniversalBaseModel):
    check_id: HealthCheckCoverageCheckId
    status: HealthCheckCoverageStatus
    scope: HealthCheckCoverageScope
    resources_considered: int
    details: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
