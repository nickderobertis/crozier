

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .currency import Currency
from .discount import Discount
from .document_insert_items_item import DocumentInsertItemsItem
from .document_insert_type import DocumentInsertType
from .document_language import DocumentLanguage
from .document_settings import DocumentSettings
from .payment_method import PaymentMethod


class DocumentInsert(UniversalBaseModel):
    vendor_id: typing.Optional[str] = None
    partner_id: int
    block_id: int
    bank_account_id: typing.Optional[int] = None
    type: DocumentInsertType
    fulfillment_date: dt.date
    due_date: dt.date
    payment_method: PaymentMethod
    language: DocumentLanguage
    currency: Currency
    conversion_rate: typing.Optional[float] = None
    electronic: typing.Optional[bool] = None
    paid: typing.Optional[bool] = None
    items: typing.Optional[typing.List[DocumentInsertItemsItem]] = None
    comment: typing.Optional[str] = None
    settings: typing.Optional[DocumentSettings] = None
    advance_invoice: typing.Optional[typing.List[int]] = None
    discount: typing.Optional[Discount] = None
    instant_payment: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
