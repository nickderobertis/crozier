

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .judge_ground_truth_metadata import JudgeGroundTruthMetadata
from .orbital_anomaly_case_summary import OrbitalAnomalyCaseSummary


class OrbitalAnomalyRunExtras(UniversalBaseModel):
    """
    Scenario-specific run-detail payload surfaced for orbital_anomaly runs.
    """

    cases: typing.List[OrbitalAnomalyCaseSummary]
    judge_ground_truth_by_call_id: typing.Dict[str, JudgeGroundTruthMetadata]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
