

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .card_installment_quote_out import CardInstallmentQuoteOut
from .conversion_out import ConversionOut
from .finance_quote_out import FinanceQuoteOut
from .profit_share_quote_out import ProfitShareQuoteOut
from .unavailable_out import UnavailableOut


class ComparisonOut(UniversalBaseModel):
    category: str
    family: str
    quotes: typing.Optional[typing.List[FinanceQuoteOut]] = None
    profit_share_quotes: typing.Optional[typing.List[ProfitShareQuoteOut]] = None
    conversions: typing.Optional[typing.List[ConversionOut]] = None
    card_quotes: typing.Optional[typing.List[CardInstallmentQuoteOut]] = None
    unavailable: typing.Optional[typing.List[UnavailableOut]] = None
    seconds: float = pydantic.Field()
    """
    How long the fan-out took.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
