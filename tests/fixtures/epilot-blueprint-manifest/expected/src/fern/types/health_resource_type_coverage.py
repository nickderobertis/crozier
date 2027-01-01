

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_resource_type_coverage_specialized_checks_item import HealthResourceTypeCoverageSpecializedChecksItem


class HealthResourceTypeCoverage(UniversalBaseModel):
    resource_type: str
    tracked: int
    readable_by_lineage: int
    missing_by_lineage: int
    read_errors: int
    unchecked: int
    specialized_checks: typing.List[HealthResourceTypeCoverageSpecializedChecksItem]
    known_blind_spots: typing.List[str] = pydantic.Field()
    """
    Type-specific contracts the current scanner explicitly does not claim to validate.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
