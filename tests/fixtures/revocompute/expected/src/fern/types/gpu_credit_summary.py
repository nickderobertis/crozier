

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gpu_credit_ledger_entry import GpuCreditLedgerEntry


class GpuCreditSummary(UniversalBaseModel):
    user_id: int
    period: str
    credit_unit_gpu_seconds: int
    monthly_grant_gpu_seconds: int
    usage_gpu_seconds: int
    adjustment_gpu_seconds: int
    remaining_gpu_seconds: int
    monthly_grant_credits: float
    usage_credits: float
    adjustment_credits: float
    remaining_credits: float
    allow_gpu_use: typing.Optional[bool] = None
    history: typing.List[GpuCreditLedgerEntry]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
