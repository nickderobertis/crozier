

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .invoice_currency import InvoiceCurrency
from .invoice_status import InvoiceStatus
from .invoice_type import InvoiceType


class Invoice(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Invoice ID/number
    """

    type: typing.Optional[InvoiceType] = None
    amount: typing.Optional[int] = None
    currency: typing.Optional[InvoiceCurrency] = None
    due_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The invoice due date. Only available for type `invoice`.
    """

    issued_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The date when the invoice was issued.
    """

    paid_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    The payment date. Only available if the invoice has status `paid`.
    """

    status: typing.Optional[InvoiceStatus] = pydantic.Field(default=None)
    """
    `settled` is only applicable to credit notes. These are usually created if 
    domains have been
    """

    url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
