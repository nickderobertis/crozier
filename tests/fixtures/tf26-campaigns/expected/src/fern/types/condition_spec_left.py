

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bank_rate_operand_side import BankRateOperandSide
from .finance_operand_metric import FinanceOperandMetric
from .profit_share_operand_metric import ProfitShareOperandMetric
from .profit_share_operand_term_unit import ProfitShareOperandTermUnit


class ConditionSpecLeft_BankRate(UniversalBaseModel):
    source: typing.Literal["bank_rate"] = "bank_rate"
    bank: str
    code: str
    side: BankRateOperandSide

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ConditionSpecLeft_Finance(UniversalBaseModel):
    source: typing.Literal["finance"] = "finance"
    bank: str
    family: str
    amount: float
    term_months: int
    metric: typing.Optional[FinanceOperandMetric] = None
    variant: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ConditionSpecLeft_ProfitShare(UniversalBaseModel):
    source: typing.Literal["profit_share"] = "profit_share"
    bank: str
    family: str
    amount: float
    term: int
    term_unit: typing.Optional[ProfitShareOperandTermUnit] = None
    currency: typing.Optional[str] = None
    metric: typing.Optional[ProfitShareOperandMetric] = None
    variant: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


ConditionSpecLeft = typing_extensions.Annotated[
    typing.Union[ConditionSpecLeft_BankRate, ConditionSpecLeft_Finance, ConditionSpecLeft_ProfitShare],
    pydantic.Field(discriminator="source"),
]
