

import typing

from ...types.eth_txn_response import EthTxnResponse
from ...types.sol_transaction_data import SolTransactionData

SendResponseSignature = typing.Union[SolTransactionData, EthTxnResponse]
