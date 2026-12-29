

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .drive_module_case_summary import DriveModuleCaseSummary
from .judge_ground_truth_metadata import JudgeGroundTruthMetadata


class DriveModuleRepairRunExtras(UniversalBaseModel):
    """
    Scenario-specific run-detail payload surfaced for drive_module_repair runs.
    """

    cases: typing.List[DriveModuleCaseSummary]
    judge_ground_truth_by_call_id: typing.Dict[str, JudgeGroundTruthMetadata]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
