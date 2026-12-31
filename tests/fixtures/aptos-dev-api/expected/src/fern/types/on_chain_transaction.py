

import typing

from .block_metadata_transaction import BlockMetadataTransaction
from .genesis_transaction import GenesisTransaction
from .user_transaction import UserTransaction

OnChainTransaction = typing.Union[GenesisTransaction, UserTransaction, BlockMetadataTransaction]
