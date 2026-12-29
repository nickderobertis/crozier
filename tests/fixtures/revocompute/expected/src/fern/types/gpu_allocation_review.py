

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gpu_allocation_review_status import GpuAllocationReviewStatus


class GpuAllocationReview(UniversalBaseModel):
    id: int
    user_id: int
    task_id: str
    stage_id: str
    slurm_job_id: str
    gpu_count: int
    started_at: float
    finished_at: typing.Optional[float] = None
    gpu_seconds: typing.Optional[int] = None
    status: GpuAllocationReviewStatus
    ledger_entry_id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
