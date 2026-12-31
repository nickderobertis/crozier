

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .correction_type import CorrectionType
from .currency import Currency
from .discount import Discount
from .document_ancestor import DocumentAncestor
from .document_item import DocumentItem
from .document_language import DocumentLanguage
from .document_notification_status import DocumentNotificationStatus
from .document_organization import DocumentOrganization
from .document_partner import DocumentPartner
from .document_settings import DocumentSettings
from .document_summary import DocumentSummary
from .document_type import DocumentType
from .online_szamla_status_enum import OnlineSzamlaStatusEnum
from .partner import Partner
from .payment_method import PaymentMethod
from .payment_status import PaymentStatus


class Document(UniversalBaseModel):
    """
    Document object representing your invoice. NOTE: partner property is deprecated. Please use document_partner instead.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The document's unique identifier.
    """

    invoice_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The document's invoice number.
    """

    type: typing.Optional[DocumentType] = None
    cancelled: typing.Optional[bool] = None
    block_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    DocumentBlock's identifier.
    """

    payment_status: typing.Optional[PaymentStatus] = None
    payment_method: typing.Optional[PaymentMethod] = None
    gross_total: typing.Optional[float] = pydantic.Field(default=None)
    """
    The document's gross total price.
    """

    currency: typing.Optional[Currency] = None
    conversion_rate: typing.Optional[float] = None
    invoice_date: typing.Optional[dt.date] = None
    fulfillment_date: typing.Optional[dt.date] = None
    due_date: typing.Optional[dt.date] = None
    paid_date: typing.Optional[dt.date] = None
    organization: typing.Optional[DocumentOrganization] = None
    partner: typing.Optional[Partner] = None
    document_partner: typing.Optional[DocumentPartner] = None
    electronic: typing.Optional[bool] = None
    comment: typing.Optional[str] = None
    tags: typing.Optional[typing.List[str]] = None
    notification_status: typing.Optional[DocumentNotificationStatus] = None
    language: typing.Optional[DocumentLanguage] = None
    items: typing.Optional[typing.List[DocumentItem]] = None
    summary: typing.Optional[DocumentSummary] = None
    settings: typing.Optional[DocumentSettings] = None
    online_szamla_status: typing.Optional[OnlineSzamlaStatusEnum] = None
    related_documents: typing.Optional[typing.List[DocumentAncestor]] = None
    discount: typing.Optional[Discount] = None
    correction_type: typing.Optional[CorrectionType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
