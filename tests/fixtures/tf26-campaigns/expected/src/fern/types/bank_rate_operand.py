

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bank_rate_operand_side import BankRateOperandSide


class BankRateOperand(UniversalBaseModel):
    """
    One buy/sell cell from a bank's live FX or precious-metal table.
    """

    bank: str
    code: str = pydantic.Field()
    """
    Canonical code such as XAU, USD or XAG.
    """

    side: BankRateOperandSide

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
