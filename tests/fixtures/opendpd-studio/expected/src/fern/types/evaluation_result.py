

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .baseline_score import BaselineScore
from .dataset_evidence import DatasetEvidence
from .evaluation_result_extra_value import EvaluationResultExtraValue
from .evaluation_result_source import EvaluationResultSource
from .evidence_type import EvidenceType
from .execution_evidence import ExecutionEvidence
from .file_ref import FileRef
from .measurement_evidence import MeasurementEvidence
from .metric_value import MetricValue
from .model_evidence import ModelEvidence
from .rf_conditions import RfConditions
from .scaling_info import ScalingInfo
from .signal_reference import SignalReference
from .signal_spec import SignalSpec
from .signal_stage import SignalStage
from .software_provenance import SoftwareProvenance
from .surrogate_coverage import SurrogateCoverage


class EvaluationResult(UniversalBaseModel):
    baselines: typing.Optional[typing.List[BaselineScore]] = None
    dataset: DatasetEvidence
    device: str
    evaluated_signal: typing.Optional[SignalSpec] = None
    evidence_type: EvidenceType
    execution: typing.Optional[ExecutionEvidence] = None
    extra: typing.Optional[typing.Dict[str, EvaluationResultExtraValue]] = None
    generated_at: typing.Optional[dt.datetime] = None
    history: typing.Optional[FileRef] = None
    ilc: typing.Optional[typing.Dict[str, typing.Any]] = None
    is_mock: typing.Optional[bool] = None
    limitations: typing.Optional[typing.List[str]] = None
    measurement: typing.Optional[MeasurementEvidence] = None
    metric_profile_id: str
    metric_profile_version: int
    metrics: typing.List[MetricValue]
    models: typing.Optional[typing.List[ModelEvidence]] = None
    n_segments: typing.Optional[int] = None
    nperseg: typing.Optional[int] = None
    numeric_mode: typing.Optional[str] = None
    reference: SignalReference
    result_id: str
    rf_conditions: typing.Optional[RfConditions] = None
    run_id: typing.Optional[str] = None
    scaling: typing.Optional[ScalingInfo] = None
    schema_version: typing.Optional[int] = None
    seed: typing.Optional[int] = None
    selected_epoch: typing.Optional[int] = None
    signal_chain: typing.Optional[typing.List[SignalStage]] = None
    software: SoftwareProvenance
    source: EvaluationResultSource
    surrogate_coverage: typing.Optional[SurrogateCoverage] = None
    valid_sample_range: typing.Optional[typing.List[typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
