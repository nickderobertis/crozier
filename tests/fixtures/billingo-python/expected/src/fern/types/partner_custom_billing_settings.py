

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .currency import Currency
from .discount import Discount
from .document_form import DocumentForm
from .document_language import DocumentLanguage
from .payment_method import PaymentMethod


class PartnerCustomBillingSettings(UniversalBaseModel):
    payment_method: typing.Optional[PaymentMethod] = None
    document_form: typing.Optional[DocumentForm] = None
    due_days: typing.Optional[int] = None
    document_currency: typing.Optional[Currency] = None
    template_language_code: typing.Optional[DocumentLanguage] = None
    discount: typing.Optional[Discount] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
