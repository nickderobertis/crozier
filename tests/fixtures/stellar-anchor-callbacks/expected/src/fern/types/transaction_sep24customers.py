

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stellar_id import StellarId


class TransactionSep24Customers(UniversalBaseModel):
    """
    The user that initiated the transaction is both the sender and receiver.
    """

    sender: typing.Optional[StellarId] = None
    receiver: typing.Optional[StellarId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
