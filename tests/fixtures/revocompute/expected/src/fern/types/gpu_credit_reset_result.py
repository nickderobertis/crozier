

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gpu_credit_summary import GpuCreditSummary


class GpuCreditResetResult(UniversalBaseModel):
    user_id: int
    period: str
    batch_id: typing.Optional[str] = None
    monthly_allowance_gpu_seconds: int
    previous_remaining_gpu_seconds: int
    reset_delta_gpu_seconds: int
    remaining_gpu_seconds: int
    changed: bool
    entry_id: int
    gpu_credit: GpuCreditSummary

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
