

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .transaction_info import TransactionInfo


class DuplicateTransaction(UniversalBaseModel):
    """
    The duplicate transaction details.
    """

    received_duplicate: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If `true`, indicates that a duplicate transaction was received.
    """

    original_transaction: typing.Optional[TransactionInfo] = pydantic.Field(default=None)
    """
    The transaction details for the original transaction, when the dispute reason is `DUPLICATE_TRANSACTION`. Currently, contains only the date and amount.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
