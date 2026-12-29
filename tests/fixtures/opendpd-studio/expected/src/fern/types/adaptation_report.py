

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .adaptation_cell import AdaptationCell
from .adaptation_report_protocol_id import AdaptationReportProtocolId
from .cell_aggregate import CellAggregate
from .condition_audit import ConditionAudit
from .condition_set import ConditionSet
from .evidence_bar import EvidenceBar
from .software_provenance import SoftwareProvenance
from .target_rule import TargetRule


class AdaptationReport(UniversalBaseModel):
    aggregates: typing.List[CellAggregate]
    budgets: typing.List[int]
    cells: typing.List[AdaptationCell]
    condition_set: ConditionSet
    conditions: typing.List[ConditionAudit]
    device: str
    evidence_bar: EvidenceBar
    generated_at: typing.Optional[dt.datetime] = None
    limitations: typing.Optional[typing.List[str]] = None
    machine: typing.Optional[typing.Dict[str, str]] = None
    metric_profile_id: str
    metric_profile_version: int
    plan_sha256: str
    protocol_id: typing.Optional[AdaptationReportProtocolId] = None
    repeats: str
    report_sha256: typing.Optional[str] = None
    schema_version: typing.Optional[int] = None
    seeds: typing.List[int]
    software: SoftwareProvenance
    target: typing.Optional[TargetRule] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
