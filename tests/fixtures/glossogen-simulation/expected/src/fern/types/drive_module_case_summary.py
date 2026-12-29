

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .drive_module_case_stage_dto import DriveModuleCaseStageDto


class DriveModuleCaseSummary(UniversalBaseModel):
    """
    Per-round case metadata for the round-timeline modal.

    One entry per round, mirroring the ``DriveModuleCaseStarted`` event.
    ``stages`` is the full ground truth (every unit's faults concatenated in
    canonical order); each stage names its unit so the modal can group by it.
    """

    round_number: int
    case_number: int
    module_count: int
    replacement_count: int
    round_time_budget_seconds: int
    stages: typing.List[DriveModuleCaseStageDto]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
