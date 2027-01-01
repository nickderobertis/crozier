

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .health_finding_check_id import HealthFindingCheckId
from .health_finding_code import HealthFindingCode
from .health_finding_evidence import HealthFindingEvidence
from .health_finding_severity import HealthFindingSeverity


class HealthFinding(UniversalBaseModel):
    check_id: HealthFindingCheckId
    code: HealthFindingCode
    severity: HealthFindingSeverity
    resource_type: str
    lineage_id: str
    target_id: typing.Optional[str] = None
    resource_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable name of the affected resource
    """

    message: str
    verdict: typing.Optional[str] = pydantic.Field(default=None)
    """
    Mechanical root-cause classification and suggested fix, when determinable
    """

    evidence: typing.Optional[HealthFindingEvidence] = pydantic.Field(default=None)
    """
    Check-specific evidence, e.g. the JSON path and referenced id of a broken reference.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
