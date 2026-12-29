

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .finance_operand_metric import FinanceOperandMetric


class FinanceOperand(UniversalBaseModel):
    """
    One metric from a like-for-like live financing quote.
    """

    bank: str
    family: str = pydantic.Field()
    """
    Comparison family, e.g. tasit-0km.
    """

    amount: float = pydantic.Field()
    """
    Financing amount in TRY.
    """

    term_months: int
    metric: typing.Optional[FinanceOperandMetric] = None
    variant: typing.Optional[str] = pydantic.Field(default=None)
    """
    Required only when a bank returns several variants for the family.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
