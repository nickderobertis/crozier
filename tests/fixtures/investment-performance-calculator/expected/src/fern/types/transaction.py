

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .transaction_transaction_type import TransactionTransactionType


class Transaction(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the transaction
    """

    account_id: str = pydantic.Field()
    """
    Account ID this transaction belongs to
    """

    security_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Security ID this transaction involves
    """

    transaction_date: dt.date = pydantic.Field()
    """
    Transaction date
    """

    settlement_date: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    Settlement date
    """

    transaction_type: TransactionTransactionType = pydantic.Field()
    """
    Transaction type
    """

    amount: float = pydantic.Field()
    """
    Transaction amount
    """

    quantity: typing.Optional[float] = pydantic.Field(default=None)
    """
    Transaction quantity
    """

    price: typing.Optional[float] = pydantic.Field(default=None)
    """
    Transaction price
    """

    fees: typing.Optional[float] = pydantic.Field(default=None)
    """
    Transaction fees
    """

    currency: str = pydantic.Field()
    """
    Transaction currency
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Transaction creation timestamp
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Transaction last updated timestamp
    """

    metadata: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Additional transaction metadata
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
