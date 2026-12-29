

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .product_out import ProductOut


class ProfitShareQuoteOut(UniversalBaseModel):
    bank: str
    product: ProductOut
    amount: float
    term: int
    currency: str
    term_unit: str
    ratio: typing.Optional[float] = None
    gross_profit: float
    net_profit: float
    gross_annual_rate: typing.Optional[float] = None
    net_annual_rate: typing.Optional[float] = None
    variant: typing.Optional[str] = None
    general: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
