

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_check_coverage import HealthCheckCoverage
from .health_resource_type_coverage import HealthResourceTypeCoverage


class HealthScanCoverage(UniversalBaseModel):
    checks: typing.List[HealthCheckCoverage]
    resource_types: typing.List[HealthResourceTypeCoverage]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
