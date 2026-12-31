

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .on_chain_transaction_info import OnChainTransactionInfo
from .user_transaction_all_of import UserTransactionAllOf
from .user_transaction_request import UserTransactionRequest
from .user_transaction_signature import UserTransactionSignature


class UserTransaction(UserTransactionAllOf, UserTransactionRequest, UserTransactionSignature, OnChainTransactionInfo):
    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
