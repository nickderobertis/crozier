

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .currency import Currency
from .document_type import DocumentType
from .payment_method import PaymentMethod
from .receipt_insert_items_item import ReceiptInsertItemsItem


class ReceiptInsert(UniversalBaseModel):
    vendor_id: typing.Optional[str] = None
    partner_id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    emails: typing.Optional[typing.List[str]] = None
    block_id: int
    type: DocumentType
    payment_method: PaymentMethod
    currency: Currency
    conversion_rate: typing.Optional[float] = None
    electronic: typing.Optional[bool] = None
    items: typing.Optional[typing.List[ReceiptInsertItemsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
