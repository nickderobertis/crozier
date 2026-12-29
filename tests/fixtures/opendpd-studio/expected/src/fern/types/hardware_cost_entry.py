

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cost_values import CostValues
from .file_ref import FileRef
from .hardware_cost_entry_source_kind import HardwareCostEntrySourceKind
from .hardware_cost_entry_source_type import HardwareCostEntrySourceType
from .metric_value import MetricValue
from .precision_module import PrecisionModule


class HardwareCostEntry(UniversalBaseModel):
    activity: str
    batch_size: typing.Optional[int] = None
    boundary: str
    clock_hz: typing.Optional[float] = None
    created_at: typing.Optional[dt.datetime] = None
    entry_id: str
    execution_semantics: str
    limitations: typing.List[str]
    lookahead_lower_bound_s: typing.Optional[float] = None
    lookahead_samples: typing.Optional[int] = None
    metric_basis: str
    metrics: typing.List[MetricValue]
    precision: typing.List[PrecisionModule]
    process: typing.Optional[str] = None
    profile_id: str
    result_sha256: str
    rf_evidence_type: str
    run_id: str
    source_file: FileRef
    source_kind: HardwareCostEntrySourceKind
    source_type: HardwareCostEntrySourceType
    stale: typing.Optional[bool] = None
    stored_parameter_count: typing.Optional[int] = None
    stored_tensor_elements: typing.Optional[int] = None
    synthetic: typing.Optional[bool] = None
    target: str
    title: str
    values: CostValues
    warmup_samples: typing.Optional[int] = None
    weights_sha256: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
