

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .product_out import ProductOut


class CardInstallmentQuoteOut(UniversalBaseModel):
    bank: str
    card: ProductOut
    amount: float
    installments: int
    installment: typing.Optional[float] = pydantic.Field(default=None)
    """
    Monthly payment, or null where the bank publishes only a rate.
    """

    total: typing.Optional[float] = None
    profit_rate: float
    derived: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
