

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .launch_pricing import LaunchPricing
from .workbench_submission_benchmark import WorkbenchSubmissionBenchmark
from .workbench_submission_model import WorkbenchSubmissionModel
from .workbench_submission_role import WorkbenchSubmissionRole
from .workbench_submission_workbench import WorkbenchSubmissionWorkbench


class WorkbenchSubmission(UniversalBaseModel):
    pricing: typing.Optional[LaunchPricing] = None
    n_concurrent_trials: typing.Optional[int] = pydantic.Field(default=None)
    """
    Harbor trial concurrency override.
    """

    benchmark: WorkbenchSubmissionBenchmark
    model: WorkbenchSubmissionModel
    cost_ceiling_usd: float = pydantic.Field()
    """
    Maximum reported trial-attempt cost for the complete campaign. Enforcement occurs after terminal attempts and can overshoot through concurrent work.
    """

    role: WorkbenchSubmissionRole
    workbench: WorkbenchSubmissionWorkbench

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
