



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .address import Address
    from .allocation import Allocation
    from .allocation_entry import AllocationEntry
    from .allowlist_entry import AllowlistEntry
    from .auction import Auction
    from .auction_contracts import AuctionContracts
    from .auction_id import AuctionId
    from .auction_status import AuctionStatus
    from .auction_txs import AuctionTxs
    from .auction_type import AuctionType
    from .bank_info import BankInfo
    from .bid import Bid, Bid_Sealed, Bid_Unsealed
    from .bid_index import BidIndex
    from .bidder import Bidder
    from .big_int_string import BigIntString
    from .bond import Bond
    from .bond_contracts import BondContracts
    from .bond_coupon import BondCoupon
    from .bond_maturity import BondMaturity
    from .bond_status import BondStatus
    from .bps import Bps
    from .central_bank import CentralBank
    from .central_bank_gov_reserve import CentralBankGovReserve
    from .central_bank_wnok import CentralBankWnok
    from .coupon_payments import CouponPayments
    from .health import Health
    from .health_chain import HealthChain
    from .health_contracts import HealthContracts
    from .health_ingestion import HealthIngestion
    from .health_status import HealthStatus
    from .hex_string import HexString
    from .history_event import HistoryEvent
    from .holder_balance import HolderBalance
    from .isin import Isin
    from .live_event_stream import LiveEventStream
    from .mutation_accepted import MutationAccepted
    from .mutation_accepted_resource import MutationAcceptedResource
    from .mutation_accepted_resource_type import MutationAcceptedResourceType
    from .mutation_accepted_status import MutationAcceptedStatus
    from .mutation_accepted_transaction import MutationAcceptedTransaction
    from .operation_attempt import OperationAttempt
    from .operation_status import OperationStatus
    from .operation_type import OperationType
    from .problem_details import ProblemDetails
    from .problem_field_error import ProblemFieldError
    from .recent_ingestion_error import RecentIngestionError
    from .registered_contract import RegisteredContract
    from .restart_outcome import RestartOutcome
    from .sealed_bid import SealedBid
    from .sealed_bid_state import SealedBidState
    from .tbd_bank import TbdBank
    from .tbd_holder import TbdHolder
    from .tbd_mint_burn_body import TbdMintBurnBody
    from .tbd_reserve import TbdReserve
    from .tbd_token import TbdToken
    from .transaction_ref import TransactionRef
    from .tx_ref import TxRef
    from .unsealed_bid import UnsealedBid
    from .wnok_mint_burn_body import WnokMintBurnBody
_dynamic_imports: typing.Dict[str, str] = {
    "Address": ".address",
    "Allocation": ".allocation",
    "AllocationEntry": ".allocation_entry",
    "AllowlistEntry": ".allowlist_entry",
    "Auction": ".auction",
    "AuctionContracts": ".auction_contracts",
    "AuctionId": ".auction_id",
    "AuctionStatus": ".auction_status",
    "AuctionTxs": ".auction_txs",
    "AuctionType": ".auction_type",
    "BankInfo": ".bank_info",
    "Bid": ".bid",
    "BidIndex": ".bid_index",
    "Bid_Sealed": ".bid",
    "Bid_Unsealed": ".bid",
    "Bidder": ".bidder",
    "BigIntString": ".big_int_string",
    "Bond": ".bond",
    "BondContracts": ".bond_contracts",
    "BondCoupon": ".bond_coupon",
    "BondMaturity": ".bond_maturity",
    "BondStatus": ".bond_status",
    "Bps": ".bps",
    "CentralBank": ".central_bank",
    "CentralBankGovReserve": ".central_bank_gov_reserve",
    "CentralBankWnok": ".central_bank_wnok",
    "CouponPayments": ".coupon_payments",
    "Health": ".health",
    "HealthChain": ".health_chain",
    "HealthContracts": ".health_contracts",
    "HealthIngestion": ".health_ingestion",
    "HealthStatus": ".health_status",
    "HexString": ".hex_string",
    "HistoryEvent": ".history_event",
    "HolderBalance": ".holder_balance",
    "Isin": ".isin",
    "LiveEventStream": ".live_event_stream",
    "MutationAccepted": ".mutation_accepted",
    "MutationAcceptedResource": ".mutation_accepted_resource",
    "MutationAcceptedResourceType": ".mutation_accepted_resource_type",
    "MutationAcceptedStatus": ".mutation_accepted_status",
    "MutationAcceptedTransaction": ".mutation_accepted_transaction",
    "OperationAttempt": ".operation_attempt",
    "OperationStatus": ".operation_status",
    "OperationType": ".operation_type",
    "ProblemDetails": ".problem_details",
    "ProblemFieldError": ".problem_field_error",
    "RecentIngestionError": ".recent_ingestion_error",
    "RegisteredContract": ".registered_contract",
    "RestartOutcome": ".restart_outcome",
    "SealedBid": ".sealed_bid",
    "SealedBidState": ".sealed_bid_state",
    "TbdBank": ".tbd_bank",
    "TbdHolder": ".tbd_holder",
    "TbdMintBurnBody": ".tbd_mint_burn_body",
    "TbdReserve": ".tbd_reserve",
    "TbdToken": ".tbd_token",
    "TransactionRef": ".transaction_ref",
    "TxRef": ".tx_ref",
    "UnsealedBid": ".unsealed_bid",
    "WnokMintBurnBody": ".wnok_mint_burn_body",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Address",
    "Allocation",
    "AllocationEntry",
    "AllowlistEntry",
    "Auction",
    "AuctionContracts",
    "AuctionId",
    "AuctionStatus",
    "AuctionTxs",
    "AuctionType",
    "BankInfo",
    "Bid",
    "BidIndex",
    "Bid_Sealed",
    "Bid_Unsealed",
    "Bidder",
    "BigIntString",
    "Bond",
    "BondContracts",
    "BondCoupon",
    "BondMaturity",
    "BondStatus",
    "Bps",
    "CentralBank",
    "CentralBankGovReserve",
    "CentralBankWnok",
    "CouponPayments",
    "Health",
    "HealthChain",
    "HealthContracts",
    "HealthIngestion",
    "HealthStatus",
    "HexString",
    "HistoryEvent",
    "HolderBalance",
    "Isin",
    "LiveEventStream",
    "MutationAccepted",
    "MutationAcceptedResource",
    "MutationAcceptedResourceType",
    "MutationAcceptedStatus",
    "MutationAcceptedTransaction",
    "OperationAttempt",
    "OperationStatus",
    "OperationType",
    "ProblemDetails",
    "ProblemFieldError",
    "RecentIngestionError",
    "RegisteredContract",
    "RestartOutcome",
    "SealedBid",
    "SealedBidState",
    "TbdBank",
    "TbdHolder",
    "TbdMintBurnBody",
    "TbdReserve",
    "TbdToken",
    "TransactionRef",
    "TxRef",
    "UnsealedBid",
    "WnokMintBurnBody",
]
