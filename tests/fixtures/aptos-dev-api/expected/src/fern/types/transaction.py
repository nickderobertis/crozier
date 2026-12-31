

import typing

from .block_metadata_transaction import BlockMetadataTransaction
from .genesis_transaction import GenesisTransaction
from .pending_transaction import PendingTransaction
from .user_transaction import UserTransaction

Transaction = typing.Union[PendingTransaction, GenesisTransaction, UserTransaction, BlockMetadataTransaction]
