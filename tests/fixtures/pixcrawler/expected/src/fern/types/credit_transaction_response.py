

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .transaction_status import TransactionStatus
from .transaction_type import TransactionType


class CreditTransactionResponse(UniversalBaseModel):
    """
    Schema for credit transaction responses.
    """

    type: TransactionType = pydantic.Field()
    """
    Transaction type
    """

    description: str = pydantic.Field()
    """
    Transaction description
    """

    amount: int = pydantic.Field()
    """
    Credit amount (positive for additions, negative for usage)
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional transaction data
    """

    id: str = pydantic.Field()
    """
    Transaction ID
    """

    account_id: str = pydantic.Field()
    """
    Credit account ID
    """

    user_id: str = pydantic.Field()
    """
    User ID
    """

    balance_after: int = pydantic.Field()
    """
    Balance after transaction
    """

    status: TransactionStatus = pydantic.Field()
    """
    Transaction status
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Transaction timestamp
    """

    is_credit: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Check if transaction adds credits.
    """

    is_debit: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Check if transaction removes credits.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
