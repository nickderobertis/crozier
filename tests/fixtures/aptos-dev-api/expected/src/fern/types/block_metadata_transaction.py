

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .block_metadata_transaction_all_of import BlockMetadataTransactionAllOf
from .on_chain_transaction_info import OnChainTransactionInfo


class BlockMetadataTransaction(BlockMetadataTransactionAllOf, OnChainTransactionInfo):
    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
