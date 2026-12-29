

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_record_submission_benchmark import RunRecordSubmissionBenchmark
from .run_record_submission_harness import RunRecordSubmissionHarness
from .run_record_submission_model import RunRecordSubmissionModel


class RunRecordSubmission(UniversalBaseModel):
    benchmark: RunRecordSubmissionBenchmark
    model: typing.Optional[RunRecordSubmissionModel] = pydantic.Field(default=None)
    """
    A submission selects exactly one route: a Hub provider, or a reviewed endpoint connection with its native wire API style.
    """

    harness: typing.Optional[RunRecordSubmissionHarness] = None
    cost_ceiling_usd: typing.Optional[float] = pydantic.Field(default=None)
    """
    Maximum reported trial-attempt cost for the complete campaign. Enforcement occurs after each terminal trial attempt and can overshoot through concurrent work.
    """

    cost_ceiling_usd_per_trial: typing.Optional[float] = pydantic.Field(default=None)
    """
    Legacy per-trial ceiling retained only so immutable existing runs remain readable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
