



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .address_type import AddressType
    from .bitcoin_cluster import BitcoinCluster
    from .cluster import Cluster
    from .create_client import CreateClient
    from .create_client_firstname import CreateClientFirstname
    from .create_client_lastname import CreateClientLastname
    from .create_client_mobile import CreateClientMobile
    from .error import Error
    from .error_status import ErrorStatus
    from .eth_cluster import EthCluster
    from .eth_txn_response import EthTxnResponse
    from .eth_txn_response_signature import EthTxnResponseSignature
    from .health_check import HealthCheck
    from .network import Network
    from .regex_address_two import RegexAddressTwo
    from .return_created_client import ReturnCreatedClient
    from .return_created_client_address import ReturnCreatedClientAddress
    from .return_created_client_address_bitcoin import ReturnCreatedClientAddressBitcoin
    from .return_created_client_address_eth import ReturnCreatedClientAddressEth
    from .return_created_client_address_sol import ReturnCreatedClientAddressSol
    from .return_created_client_address_usdc import ReturnCreatedClientAddressUsdc
    from .return_created_client_firstname import ReturnCreatedClientFirstname
    from .return_created_client_id import ReturnCreatedClientId
    from .return_created_client_lastname import ReturnCreatedClientLastname
    from .return_created_client_mobile import ReturnCreatedClientMobile
    from .return_created_client_status import ReturnCreatedClientStatus
    from .sol_transaction_data import SolTransactionData
    from .sol_transaction_data_meta import SolTransactionDataMeta
    from .sol_transaction_data_meta_status import SolTransactionDataMetaStatus
    from .sol_transaction_data_transaction import SolTransactionDataTransaction
    from .sol_transaction_data_transaction_message import SolTransactionDataTransactionMessage
    from .sol_transaction_data_transaction_message_header import SolTransactionDataTransactionMessageHeader
    from .sol_transaction_data_transaction_message_instructions_item import (
        SolTransactionDataTransactionMessageInstructionsItem,
    )
    from .transaction_send_query import TransactionSendQuery
    from .transaction_send_query_cluster import TransactionSendQueryCluster
    from .txn_array import TxnArray
    from .txn_get_query_by_hash import TxnGetQueryByHash
    from .txn_get_response_by_hash import TxnGetResponseByHash
    from .txn_get_response_by_hash_status import TxnGetResponseByHashStatus
    from .txn_type import TxnType
    from .txn_type_cluster import TxnTypeCluster
    from .usdc_cluster import UsdcCluster
_dynamic_imports: typing.Dict[str, str] = {
    "AddressType": ".address_type",
    "BitcoinCluster": ".bitcoin_cluster",
    "Cluster": ".cluster",
    "CreateClient": ".create_client",
    "CreateClientFirstname": ".create_client_firstname",
    "CreateClientLastname": ".create_client_lastname",
    "CreateClientMobile": ".create_client_mobile",
    "Error": ".error",
    "ErrorStatus": ".error_status",
    "EthCluster": ".eth_cluster",
    "EthTxnResponse": ".eth_txn_response",
    "EthTxnResponseSignature": ".eth_txn_response_signature",
    "HealthCheck": ".health_check",
    "Network": ".network",
    "RegexAddressTwo": ".regex_address_two",
    "ReturnCreatedClient": ".return_created_client",
    "ReturnCreatedClientAddress": ".return_created_client_address",
    "ReturnCreatedClientAddressBitcoin": ".return_created_client_address_bitcoin",
    "ReturnCreatedClientAddressEth": ".return_created_client_address_eth",
    "ReturnCreatedClientAddressSol": ".return_created_client_address_sol",
    "ReturnCreatedClientAddressUsdc": ".return_created_client_address_usdc",
    "ReturnCreatedClientFirstname": ".return_created_client_firstname",
    "ReturnCreatedClientId": ".return_created_client_id",
    "ReturnCreatedClientLastname": ".return_created_client_lastname",
    "ReturnCreatedClientMobile": ".return_created_client_mobile",
    "ReturnCreatedClientStatus": ".return_created_client_status",
    "SolTransactionData": ".sol_transaction_data",
    "SolTransactionDataMeta": ".sol_transaction_data_meta",
    "SolTransactionDataMetaStatus": ".sol_transaction_data_meta_status",
    "SolTransactionDataTransaction": ".sol_transaction_data_transaction",
    "SolTransactionDataTransactionMessage": ".sol_transaction_data_transaction_message",
    "SolTransactionDataTransactionMessageHeader": ".sol_transaction_data_transaction_message_header",
    "SolTransactionDataTransactionMessageInstructionsItem": ".sol_transaction_data_transaction_message_instructions_item",
    "TransactionSendQuery": ".transaction_send_query",
    "TransactionSendQueryCluster": ".transaction_send_query_cluster",
    "TxnArray": ".txn_array",
    "TxnGetQueryByHash": ".txn_get_query_by_hash",
    "TxnGetResponseByHash": ".txn_get_response_by_hash",
    "TxnGetResponseByHashStatus": ".txn_get_response_by_hash_status",
    "TxnType": ".txn_type",
    "TxnTypeCluster": ".txn_type_cluster",
    "UsdcCluster": ".usdc_cluster",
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
    "AddressType",
    "BitcoinCluster",
    "Cluster",
    "CreateClient",
    "CreateClientFirstname",
    "CreateClientLastname",
    "CreateClientMobile",
    "Error",
    "ErrorStatus",
    "EthCluster",
    "EthTxnResponse",
    "EthTxnResponseSignature",
    "HealthCheck",
    "Network",
    "RegexAddressTwo",
    "ReturnCreatedClient",
    "ReturnCreatedClientAddress",
    "ReturnCreatedClientAddressBitcoin",
    "ReturnCreatedClientAddressEth",
    "ReturnCreatedClientAddressSol",
    "ReturnCreatedClientAddressUsdc",
    "ReturnCreatedClientFirstname",
    "ReturnCreatedClientId",
    "ReturnCreatedClientLastname",
    "ReturnCreatedClientMobile",
    "ReturnCreatedClientStatus",
    "SolTransactionData",
    "SolTransactionDataMeta",
    "SolTransactionDataMetaStatus",
    "SolTransactionDataTransaction",
    "SolTransactionDataTransactionMessage",
    "SolTransactionDataTransactionMessageHeader",
    "SolTransactionDataTransactionMessageInstructionsItem",
    "TransactionSendQuery",
    "TransactionSendQueryCluster",
    "TxnArray",
    "TxnGetQueryByHash",
    "TxnGetResponseByHash",
    "TxnGetResponseByHashStatus",
    "TxnType",
    "TxnTypeCluster",
    "UsdcCluster",
]
