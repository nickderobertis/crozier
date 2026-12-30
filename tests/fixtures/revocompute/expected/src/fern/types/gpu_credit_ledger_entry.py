

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gpu_credit_ledger_entry_kind import GpuCreditLedgerEntryKind


class GpuCreditLedgerEntry(UniversalBaseModel):
    id: int
    period: str
    kind: GpuCreditLedgerEntryKind
    gpu_seconds: int
    task_id: typing.Optional[str] = None
    stage_id: typing.Optional[str] = None
    slurm_job_id: typing.Optional[str] = None
    actor_user_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Admin-only projection.
    """

    reason: typing.Optional[str] = None
    created_at: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
