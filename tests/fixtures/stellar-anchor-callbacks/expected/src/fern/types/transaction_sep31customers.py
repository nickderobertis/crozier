

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stellar_id import StellarId


class TransactionSep31Customers(UniversalBaseModel):
    """
    The Identification info of the sending and receiving customers. If they were created through [SEP-12](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0012.md),
    this object should contain the SEP-12 customer `id`. Otherwise, the `account` address of the customer.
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
