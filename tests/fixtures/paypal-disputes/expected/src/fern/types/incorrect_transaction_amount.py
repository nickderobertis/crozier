

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cryptocurrency import Cryptocurrency
from .date_time import DateTime
from .money import Money


class IncorrectTransactionAmount(UniversalBaseModel):
    """
    The incorrect transaction amount details.
    """

    correct_transaction_amount: typing.Optional[Money] = None
    correct_transaction_asset: typing.Optional[Cryptocurrency] = pydantic.Field(default=None)
    """
    The correct asset quantity of the transaction.
    """

    correct_transaction_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the customer created the transaction, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
