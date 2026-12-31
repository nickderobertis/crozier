

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .category import Category
from .currency import Currency
from .spending_payment_method import SpendingPaymentMethod


class SpendingSave(UniversalBaseModel):
    currency: Currency
    conversion_rate: typing.Optional[float] = None
    total_gross: float
    total_gross_huf: float
    total_vat_amount: float
    total_vat_amount_huf: float
    fulfillment_date: dt.date
    paid_at: typing.Optional[dt.date] = None
    category: Category
    comment: typing.Optional[str] = None
    invoice_number: typing.Optional[str] = None
    invoice_date: typing.Optional[dt.date] = None
    due_date: typing.Optional[dt.date] = None
    payment_method: SpendingPaymentMethod
    partner_id: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
