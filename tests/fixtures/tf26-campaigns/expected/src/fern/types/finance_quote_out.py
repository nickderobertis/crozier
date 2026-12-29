

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payment_row_out import PaymentRowOut
from .product_out import ProductOut


class FinanceQuoteOut(UniversalBaseModel):
    bank: str
    product: ProductOut
    amount: float
    term: int
    installment: typing.Optional[float] = pydantic.Field(default=None)
    """
    Monthly payment, or null where the bank publishes only a rate.
    """

    total: typing.Optional[float] = None
    profit_rate: float
    annual_cost_rate: typing.Optional[float] = None
    fees: typing.Optional[typing.Dict[str, float]] = None
    variant: typing.Optional[str] = pydantic.Field(default=None)
    """
    e.g. "sigortali" / "sigortasiz". Empty where the bank does not split.
    """

    general: typing.Optional[bool] = None
    derived: typing.Optional[bool] = None
    schedule: typing.Optional[typing.List[PaymentRowOut]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
