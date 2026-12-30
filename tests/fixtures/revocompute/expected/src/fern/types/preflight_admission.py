

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .preflight_admission_gpu_capacity import PreflightAdmissionGpuCapacity
from .preflight_admission_infrastructure_status import PreflightAdmissionInfrastructureStatus
from .preflight_admission_scheduler_capacity import PreflightAdmissionSchedulerCapacity


class PreflightAdmission(UniversalBaseModel):
    allowed: bool
    runner_ready: typing.Optional[bool] = None
    infrastructure_ready: typing.Optional[bool] = None
    infrastructure_status: typing.Optional[PreflightAdmissionInfrastructureStatus] = None
    infrastructure_stale: typing.Optional[bool] = None
    scheduler_capacity: typing.Optional[PreflightAdmissionSchedulerCapacity] = None
    gpu_capacity: typing.Optional[PreflightAdmissionGpuCapacity] = None
    gpu_credit_sufficient: typing.Optional[bool] = None
    gpu_credit_remaining_seconds: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
