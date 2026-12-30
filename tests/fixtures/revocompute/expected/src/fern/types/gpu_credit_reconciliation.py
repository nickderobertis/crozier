

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .gpu_allocation_review import GpuAllocationReview
from .gpu_credit_reconciliation_result import GpuCreditReconciliationResult


class GpuCreditReconciliation(UniversalBaseModel):
    result: typing.Optional[GpuCreditReconciliationResult] = None
    allocations: typing.List[GpuAllocationReview]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
