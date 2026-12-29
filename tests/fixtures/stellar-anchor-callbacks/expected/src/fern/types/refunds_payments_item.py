

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .amount import Amount
from .refunds_payments_item_id_type import RefundsPaymentsItemIdType


class RefundsPaymentsItem(UniversalBaseModel):
    id: typing.Optional[str] = None
    id_type: typing.Optional[RefundsPaymentsItemIdType] = None
    amount: typing.Optional[Amount] = None
    fee: typing.Optional[Amount] = None
    requested_at: typing.Optional[dt.datetime] = None
    refunded_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
