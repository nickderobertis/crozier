

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .genesis_transaction_all_of import GenesisTransactionAllOf
from .on_chain_transaction_info import OnChainTransactionInfo


class GenesisTransaction(GenesisTransactionAllOf, OnChainTransactionInfo):
    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
