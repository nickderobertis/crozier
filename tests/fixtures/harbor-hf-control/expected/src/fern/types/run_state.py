

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_state_desired_state import RunStateDesiredState
from .run_state_parent_jobs_item import RunStateParentJobsItem
from .run_state_schema_version import RunStateSchemaVersion


class RunState(UniversalBaseModel):
    schema_version: RunStateSchemaVersion
    run_id: str
    revision: int
    updated_at: dt.datetime
    desired_state: RunStateDesiredState
    actor: str
    acknowledged_parent_failures: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Owned parent error IDs explicitly acknowledged by operator resume; not Job status or retry state.
    """

    parent_jobs: typing.List[RunStateParentJobsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
