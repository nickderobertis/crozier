

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bulk_runner_status import BulkRunnerStatus


class TasksActive(UniversalBaseModel):
    wayback: BulkRunnerStatus
    sync: BulkRunnerStatus
    policy: BulkRunnerStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
