

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FinanceDebtSummaryResponse(UniversalBaseModel):
    total_debts: float
    total_loans: float
    active_debt_count: int
    active_loan_count: int
    total_debt_remaining: float
    total_loan_remaining: float
    net_position: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
