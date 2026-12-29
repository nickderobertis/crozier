

from __future__ import annotations

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.amount import Amount
from ...types.fee_details import FeeDetails
from ...types.memo_type import MemoType
from ...types.refunds import Refunds
from ...types.status_sep24 import StatusSep24
from ...types.status_sep31 import StatusSep31
from ...types.stellar_id import StellarId
from ...types.stellar_transaction import StellarTransaction
from ...types.transaction_sep24customers import TransactionSep24Customers
from ...types.transaction_sep24kind import TransactionSep24Kind
from ...types.transaction_sep31customers import TransactionSep31Customers
from ...types.transaction_sep31kind import TransactionSep31Kind


class EventPayloadTransaction_24(UniversalBaseModel):
    sep: typing.Literal["24"] = "24"
    id: str
    kind: TransactionSep24Kind
    status: StatusSep24
    type: typing.Optional[str] = None
    amount_expected: Amount
    amount_in: typing.Optional[Amount] = None
    amount_out: typing.Optional[Amount] = None
    fee_details: typing.Optional[FeeDetails] = None
    quote_id: typing.Optional[str] = None
    started_at: dt.datetime
    updated_at: typing.Optional[dt.datetime] = None
    completed_at: typing.Optional[dt.datetime] = None
    transfer_received_at: typing.Optional[dt.datetime] = None
    user_action_required_by: typing.Optional[dt.datetime] = None
    message: typing.Optional[str] = None
    refunds: typing.Optional[Refunds] = None
    stellar_transactions: typing.Optional[typing.List[StellarTransaction]] = None
    source_account: typing.Optional[str] = None
    destination_account: str
    external_transaction_id: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    memo_type: typing.Optional[MemoType] = None
    refund_memo: typing.Optional[str] = None
    refund_memo_type: typing.Optional[MemoType] = None
    client_domain: typing.Optional[str] = None
    client_name: typing.Optional[str] = None
    customers: typing.Optional[TransactionSep24Customers] = None
    creator: typing.Optional[StellarId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventPayloadTransaction_31(UniversalBaseModel):
    sep: typing.Literal["31"] = "31"
    id: str
    kind: TransactionSep31Kind
    status: StatusSep31
    type: typing.Optional[str] = None
    amount_expected: typing.Optional[Amount] = None
    amount_in: typing.Optional[Amount] = None
    amount_out: typing.Optional[Amount] = None
    fee_details: typing.Optional[FeeDetails] = None
    quote_id: typing.Optional[str] = None
    started_at: dt.datetime
    updated_at: typing.Optional[dt.datetime] = None
    completed_at: typing.Optional[dt.datetime] = None
    transfer_received_at: typing.Optional[dt.datetime] = None
    user_action_required_by: typing.Optional[dt.datetime] = None
    message: typing.Optional[str] = None
    refunds: typing.Optional[Refunds] = None
    stellar_transactions: typing.Optional[typing.List[StellarTransaction]] = None
    source_account: typing.Optional[str] = None
    destination_account: typing.Optional[str] = None
    external_transaction_id: typing.Optional[str] = None
    memo: typing.Optional[str] = None
    memo_type: typing.Optional[MemoType] = None
    refund_memo: typing.Optional[str] = None
    refund_memo_type: typing.Optional[MemoType] = None
    client_domain: typing.Optional[str] = None
    client_name: typing.Optional[str] = None
    customers: typing.Optional[TransactionSep31Customers] = None
    creator: typing.Optional[StellarId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


EventPayloadTransaction = typing_extensions.Annotated[
    typing.Union[EventPayloadTransaction_24, EventPayloadTransaction_31], pydantic.Field(discriminator="sep")
]
