

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .profit_share_operand_metric import ProfitShareOperandMetric
from .profit_share_operand_term_unit import ProfitShareOperandTermUnit


class ProfitShareOperand(UniversalBaseModel):
    """
    One metric from a live participation-account quote.
    """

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
