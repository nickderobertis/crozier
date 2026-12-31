

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .payment_method import PaymentMethod


class PaymentHistory(UniversalBaseModel):
    date: dt.date
    price: float
    payment_method: PaymentMethod
    voucher_number: typing.Optional[str] = None
    conversion_rate: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
