

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_job_status import BatchJobStatus


class GetBatchJobV1Response(UniversalBaseModel):
    status: BatchJobStatus
    result: typing.Optional[str] = None
    duration: str
    num_tasks_pending: typing.Optional[int] = None
    num_tasks_completed: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
