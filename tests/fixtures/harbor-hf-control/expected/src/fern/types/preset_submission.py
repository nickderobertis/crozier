

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .preset_submission_benchmark import PresetSubmissionBenchmark
from .preset_submission_harness import PresetSubmissionHarness
from .preset_submission_model import PresetSubmissionModel
from .preset_submission_role import PresetSubmissionRole


class PresetSubmission(UniversalBaseModel):
    benchmark: PresetSubmissionBenchmark
    model: PresetSubmissionModel
    harness: PresetSubmissionHarness
    n_concurrent_trials: typing.Optional[int] = pydantic.Field(default=None)
    """
    Harbor trial concurrency override.
    """

    cost_ceiling_usd: float = pydantic.Field()
    """
    Maximum reported trial-attempt cost for the complete campaign. Enforcement occurs after terminal attempts and can overshoot through concurrent work.
    """

    role: typing.Optional[PresetSubmissionRole] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
