

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .amount import Amount
from .fee_details import FeeDetails
from .memo_type import MemoType
from .refunds import Refunds
from .status_sep31 import StatusSep31
from .stellar_id import StellarId
from .stellar_transaction import StellarTransaction
from .transaction_sep31customers import TransactionSep31Customers
from .transaction_sep31kind import TransactionSep31Kind


class TransactionSep31(UniversalBaseModel):
    id: str
    kind: TransactionSep31Kind
    status: StatusSep31
    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    This field is always empty for SEP-31 transactions.
    """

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
    refund_memo: typing.Optional[str] = pydantic.Field(default=None)
    """
    if provided, this memo should be used for refund transactions.
    """

    refund_memo_type: typing.Optional[MemoType] = None
    client_domain: typing.Optional[str] = None
    client_name: typing.Optional[str] = None
    customers: typing.Optional[TransactionSep31Customers] = pydantic.Field(default=None)
    """
    The Identification info of the sending and receiving customers. If they were created through [SEP-12](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md),
    this object should contain the SEP-12 customer `id`. Otherwise, the `account` address of the customer.
    """

    creator: typing.Optional[StellarId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
