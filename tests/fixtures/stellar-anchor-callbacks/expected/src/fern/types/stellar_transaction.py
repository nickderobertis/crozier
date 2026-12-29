

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stellar_transaction_memo_type import StellarTransactionMemoType
from .stellar_transaction_payments_item import StellarTransactionPaymentsItem


class StellarTransaction(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The ID of the transaction in the Stellar network.
    """

    memo: typing.Optional[str] = pydantic.Field(default=None)
    """
    The memo of the transaction in the Stellar network.
    """

    memo_type: typing.Optional[StellarTransactionMemoType] = pydantic.Field(default=None)
    """
    The memo type of the transaction in the Stellar network. Should be present if memo is not null.
    """

    created_at: dt.datetime = pydantic.Field()
    """
    The time the transaction was registered in the Stellar network.
    """

    envelope: str = pydantic.Field()
    """
    The transaction envelope, containing all the transaction information.
    """

    payments: typing.List[StellarTransactionPaymentsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
