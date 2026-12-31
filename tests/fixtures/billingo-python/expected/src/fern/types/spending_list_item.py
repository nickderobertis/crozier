

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .category import Category
from .currency import Currency
from .spending_partner import SpendingPartner
from .spending_payment_method import SpendingPaymentMethod


class SpendingListItem(UniversalBaseModel):
    id: typing.Optional[int] = None
    organization_id: typing.Optional[int] = None
    category: typing.Optional[Category] = None
    paid_at: typing.Optional[dt.date] = None
    fulfillment_date: typing.Optional[dt.date] = None
    partner: typing.Optional[SpendingPartner] = None
    invoice_number: typing.Optional[str] = None
    currency: typing.Optional[Currency] = None
    conversion_rate: typing.Optional[float] = None
    total_gross: typing.Optional[float] = None
    total_gross_local: typing.Optional[float] = None
    total_vat_amount: typing.Optional[float] = None
    total_vat_amount_local: typing.Optional[float] = None
    invoice_date: typing.Optional[dt.date] = None
    due_date: typing.Optional[dt.date] = None
    payment_method: typing.Optional[SpendingPaymentMethod] = None
    comment: typing.Optional[str] = None
    is_created_by_nav: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
