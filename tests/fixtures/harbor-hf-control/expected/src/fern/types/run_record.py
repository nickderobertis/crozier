

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .launch_pricing import LaunchPricing
from .run_record_operator_selection import RunRecordOperatorSelection
from .run_record_role import RunRecordRole
from .run_record_schema_version import RunRecordSchemaVersion
from .run_record_submission import RunRecordSubmission
from .run_record_workbench_recipe import RunRecordWorkbenchRecipe


class RunRecord(UniversalBaseModel):
    schema_version: RunRecordSchemaVersion
    run_id: str
    created_at: dt.datetime
    submitted_by: str
    role: RunRecordRole
    harbor_revision: str
    submission: RunRecordSubmission
    workbench_recipe: typing.Optional[RunRecordWorkbenchRecipe] = pydantic.Field(default=None)
    """
    Immutable Workbench display provenance. Recipe revision is submission.harness.version; execution remains in harbor_job_config.
    """

    pricing: typing.Optional[LaunchPricing] = None
    harbor_job_config: typing.Dict[str, typing.Any]
    operator_selection: typing.Optional[RunRecordOperatorSelection] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
