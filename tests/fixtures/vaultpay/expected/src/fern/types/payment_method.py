

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ach_bank_account_summary import AchBankAccountSummary
from .card_summary import CardSummary
from .payment_method_type import PaymentMethodType


class PaymentMethod(UniversalBaseModel):
    id: typing.Optional[str] = None
    type: typing.Optional[PaymentMethodType] = None
    card: typing.Optional[CardSummary] = None
    ach_bank_account: typing.Optional[AchBankAccountSummary] = None
    created_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
