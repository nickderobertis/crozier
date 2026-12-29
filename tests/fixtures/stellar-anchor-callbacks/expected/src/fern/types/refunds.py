

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .amount import Amount
from .refunds_payments_item import RefundsPaymentsItem


class Refunds(UniversalBaseModel):
    amount_refunded: typing.Optional[Amount] = None
    amount_fee: typing.Optional[Amount] = None
    payments: typing.Optional[typing.List[RefundsPaymentsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
