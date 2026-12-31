



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .account import Account
    from .account_resource import AccountResource
    from .account_signature import (
        AccountSignature,
        AccountSignature_Ed25519Signature,
        AccountSignature_MultiEd25519Signature,
    )
    from .activities import Activities
    from .activity import Activity
    from .activity_id import ActivityId
    from .activity_sort import ActivitySort
    from .address import Address
    from .aptos_error import AptosError
    from .block_metadata_transaction import BlockMetadataTransaction
    from .block_metadata_transaction_all_of import BlockMetadataTransactionAllOf
    from .collection import Collection
    from .collection_id import CollectionId
    from .collections import Collections
    from .delete_module import DeleteModule
    from .delete_resource import DeleteResource
    from .delete_table_item import DeleteTableItem
    from .direct_write_set import DirectWriteSet
    from .ed25519signature import Ed25519Signature
    from .entry_function_id import EntryFunctionId
    from .entry_function_payload import EntryFunctionPayload
    from .event import Event
    from .event_key import EventKey
    from .event_sequence_number import EventSequenceNumber
    from .genesis_transaction import GenesisTransaction
    from .genesis_transaction_all_of import GenesisTransactionAllOf
    from .hex_encoded_bytes import HexEncodedBytes
    from .image_content import ImageContent
    from .image_content_type import ImageContentType
    from .ledger_info import LedgerInfo
    from .ledger_version import LedgerVersion
    from .meta_content import MetaContent
    from .mint_activity import MintActivity
    from .mint_activity_type import MintActivityType
    from .module_bundle_payload import ModuleBundlePayload
    from .move_ability import MoveAbility
    from .move_function import MoveFunction
    from .move_function_generic_type_params import MoveFunctionGenericTypeParams
    from .move_function_visibility import MoveFunctionVisibility
    from .move_module import MoveModule
    from .move_module_abi import MoveModuleAbi
    from .move_module_id import MoveModuleId
    from .move_script import MoveScript
    from .move_struct import MoveStruct
    from .move_struct_field import MoveStructField
    from .move_struct_generic_type_params import MoveStructGenericTypeParams
    from .move_struct_tag_id import MoveStructTagId
    from .move_type_id import MoveTypeId
    from .move_type_tag_id import MoveTypeTagId
    from .move_value import MoveValue
    from .multi_agent_signature import MultiAgentSignature
    from .multi_ed25519signature import MultiEd25519Signature
    from .on_chain_transaction import OnChainTransaction
    from .on_chain_transaction_info import OnChainTransactionInfo
    from .ownership import Ownership
    from .ownership_id import OwnershipId
    from .ownership_source import OwnershipSource
    from .ownerships import Ownerships
    from .pending_transaction import PendingTransaction
    from .pending_transaction_all_of import PendingTransactionAllOf
    from .royalties import Royalties
    from .royalty import Royalty
    from .script import Script
    from .script_payload import ScriptPayload
    from .script_write_set import ScriptWriteSet
    from .submit_transaction_request import SubmitTransactionRequest
    from .table_item_deletion import TableItemDeletion
    from .table_item_request import TableItemRequest
    from .table_item_write import TableItemWrite
    from .timestamp_sec import TimestampSec
    from .timestamp_usec import TimestampUsec
    from .token import Token
    from .token_id import TokenId
    from .token_ids import TokenIds
    from .token_meta_attribute import TokenMetaAttribute
    from .token_meta_data import TokenMetaData
    from .tokens import Tokens
    from .transaction import Transaction
    from .transaction_payload import TransactionPayload
    from .transaction_signature import (
        TransactionSignature,
        TransactionSignature_Ed25519Signature,
        TransactionSignature_MultiAgentSignature,
        TransactionSignature_MultiEd25519Signature,
    )
    from .uint64 import Uint64
    from .user_activity_type import UserActivityType
    from .user_transaction import UserTransaction
    from .user_transaction_all_of import UserTransactionAllOf
    from .user_transaction_request import UserTransactionRequest
    from .user_transaction_signature import UserTransactionSignature
    from .write_module import WriteModule
    from .write_resource import WriteResource
    from .write_set import WriteSet, WriteSet_DirectWriteSet, WriteSet_ScriptWriteSet
    from .write_set_change import (
        WriteSetChange,
        WriteSetChange_DeleteModule,
        WriteSetChange_DeleteResource,
        WriteSetChange_DeleteTableItem,
        WriteSetChange_WriteModule,
        WriteSetChange_WriteResource,
        WriteSetChange_WriteTableItem,
    )
    from .write_set_payload import WriteSetPayload
    from .write_table_item import WriteTableItem
_dynamic_imports: typing.Dict[str, str] = {
    "Account": ".account",
    "AccountResource": ".account_resource",
    "AccountSignature": ".account_signature",
    "AccountSignature_Ed25519Signature": ".account_signature",
    "AccountSignature_MultiEd25519Signature": ".account_signature",
    "Activities": ".activities",
    "Activity": ".activity",
    "ActivityId": ".activity_id",
    "ActivitySort": ".activity_sort",
    "Address": ".address",
    "AptosError": ".aptos_error",
    "BlockMetadataTransaction": ".block_metadata_transaction",
    "BlockMetadataTransactionAllOf": ".block_metadata_transaction_all_of",
    "Collection": ".collection",
    "CollectionId": ".collection_id",
    "Collections": ".collections",
    "DeleteModule": ".delete_module",
    "DeleteResource": ".delete_resource",
    "DeleteTableItem": ".delete_table_item",
    "DirectWriteSet": ".direct_write_set",
    "Ed25519Signature": ".ed25519signature",
    "EntryFunctionId": ".entry_function_id",
    "EntryFunctionPayload": ".entry_function_payload",
    "Event": ".event",
    "EventKey": ".event_key",
    "EventSequenceNumber": ".event_sequence_number",
    "GenesisTransaction": ".genesis_transaction",
    "GenesisTransactionAllOf": ".genesis_transaction_all_of",
    "HexEncodedBytes": ".hex_encoded_bytes",
    "ImageContent": ".image_content",
    "ImageContentType": ".image_content_type",
    "LedgerInfo": ".ledger_info",
    "LedgerVersion": ".ledger_version",
    "MetaContent": ".meta_content",
    "MintActivity": ".mint_activity",
    "MintActivityType": ".mint_activity_type",
    "ModuleBundlePayload": ".module_bundle_payload",
    "MoveAbility": ".move_ability",
    "MoveFunction": ".move_function",
    "MoveFunctionGenericTypeParams": ".move_function_generic_type_params",
    "MoveFunctionVisibility": ".move_function_visibility",
    "MoveModule": ".move_module",
    "MoveModuleAbi": ".move_module_abi",
    "MoveModuleId": ".move_module_id",
    "MoveScript": ".move_script",
    "MoveStruct": ".move_struct",
    "MoveStructField": ".move_struct_field",
    "MoveStructGenericTypeParams": ".move_struct_generic_type_params",
    "MoveStructTagId": ".move_struct_tag_id",
    "MoveTypeId": ".move_type_id",
    "MoveTypeTagId": ".move_type_tag_id",
    "MoveValue": ".move_value",
    "MultiAgentSignature": ".multi_agent_signature",
    "MultiEd25519Signature": ".multi_ed25519signature",
    "OnChainTransaction": ".on_chain_transaction",
    "OnChainTransactionInfo": ".on_chain_transaction_info",
    "Ownership": ".ownership",
    "OwnershipId": ".ownership_id",
    "OwnershipSource": ".ownership_source",
    "Ownerships": ".ownerships",
    "PendingTransaction": ".pending_transaction",
    "PendingTransactionAllOf": ".pending_transaction_all_of",
    "Royalties": ".royalties",
    "Royalty": ".royalty",
    "Script": ".script",
    "ScriptPayload": ".script_payload",
    "ScriptWriteSet": ".script_write_set",
    "SubmitTransactionRequest": ".submit_transaction_request",
    "TableItemDeletion": ".table_item_deletion",
    "TableItemRequest": ".table_item_request",
    "TableItemWrite": ".table_item_write",
    "TimestampSec": ".timestamp_sec",
    "TimestampUsec": ".timestamp_usec",
    "Token": ".token",
    "TokenId": ".token_id",
    "TokenIds": ".token_ids",
    "TokenMetaAttribute": ".token_meta_attribute",
    "TokenMetaData": ".token_meta_data",
    "Tokens": ".tokens",
    "Transaction": ".transaction",
    "TransactionPayload": ".transaction_payload",
    "TransactionSignature": ".transaction_signature",
    "TransactionSignature_Ed25519Signature": ".transaction_signature",
    "TransactionSignature_MultiAgentSignature": ".transaction_signature",
    "TransactionSignature_MultiEd25519Signature": ".transaction_signature",
    "Uint64": ".uint64",
    "UserActivityType": ".user_activity_type",
    "UserTransaction": ".user_transaction",
    "UserTransactionAllOf": ".user_transaction_all_of",
    "UserTransactionRequest": ".user_transaction_request",
    "UserTransactionSignature": ".user_transaction_signature",
    "WriteModule": ".write_module",
    "WriteResource": ".write_resource",
    "WriteSet": ".write_set",
    "WriteSetChange": ".write_set_change",
    "WriteSetChange_DeleteModule": ".write_set_change",
    "WriteSetChange_DeleteResource": ".write_set_change",
    "WriteSetChange_DeleteTableItem": ".write_set_change",
    "WriteSetChange_WriteModule": ".write_set_change",
    "WriteSetChange_WriteResource": ".write_set_change",
    "WriteSetChange_WriteTableItem": ".write_set_change",
    "WriteSetPayload": ".write_set_payload",
    "WriteSet_DirectWriteSet": ".write_set",
    "WriteSet_ScriptWriteSet": ".write_set",
    "WriteTableItem": ".write_table_item",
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
    "Account",
    "AccountResource",
    "AccountSignature",
    "AccountSignature_Ed25519Signature",
    "AccountSignature_MultiEd25519Signature",
    "Activities",
    "Activity",
    "ActivityId",
    "ActivitySort",
    "Address",
    "AptosError",
    "BlockMetadataTransaction",
    "BlockMetadataTransactionAllOf",
    "Collection",
    "CollectionId",
    "Collections",
    "DeleteModule",
    "DeleteResource",
    "DeleteTableItem",
    "DirectWriteSet",
    "Ed25519Signature",
    "EntryFunctionId",
    "EntryFunctionPayload",
    "Event",
    "EventKey",
    "EventSequenceNumber",
    "GenesisTransaction",
    "GenesisTransactionAllOf",
    "HexEncodedBytes",
    "ImageContent",
    "ImageContentType",
    "LedgerInfo",
    "LedgerVersion",
    "MetaContent",
    "MintActivity",
    "MintActivityType",
    "ModuleBundlePayload",
    "MoveAbility",
    "MoveFunction",
    "MoveFunctionGenericTypeParams",
    "MoveFunctionVisibility",
    "MoveModule",
    "MoveModuleAbi",
    "MoveModuleId",
    "MoveScript",
    "MoveStruct",
    "MoveStructField",
    "MoveStructGenericTypeParams",
    "MoveStructTagId",
    "MoveTypeId",
    "MoveTypeTagId",
    "MoveValue",
    "MultiAgentSignature",
    "MultiEd25519Signature",
    "OnChainTransaction",
    "OnChainTransactionInfo",
    "Ownership",
    "OwnershipId",
    "OwnershipSource",
    "Ownerships",
    "PendingTransaction",
    "PendingTransactionAllOf",
    "Royalties",
    "Royalty",
    "Script",
    "ScriptPayload",
    "ScriptWriteSet",
    "SubmitTransactionRequest",
    "TableItemDeletion",
    "TableItemRequest",
    "TableItemWrite",
    "TimestampSec",
    "TimestampUsec",
    "Token",
    "TokenId",
    "TokenIds",
    "TokenMetaAttribute",
    "TokenMetaData",
    "Tokens",
    "Transaction",
    "TransactionPayload",
    "TransactionSignature",
    "TransactionSignature_Ed25519Signature",
    "TransactionSignature_MultiAgentSignature",
    "TransactionSignature_MultiEd25519Signature",
    "Uint64",
    "UserActivityType",
    "UserTransaction",
    "UserTransactionAllOf",
    "UserTransactionRequest",
    "UserTransactionSignature",
    "WriteModule",
    "WriteResource",
    "WriteSet",
    "WriteSetChange",
    "WriteSetChange_DeleteModule",
    "WriteSetChange_DeleteResource",
    "WriteSetChange_DeleteTableItem",
    "WriteSetChange_WriteModule",
    "WriteSetChange_WriteResource",
    "WriteSetChange_WriteTableItem",
    "WriteSetPayload",
    "WriteSet_DirectWriteSet",
    "WriteSet_ScriptWriteSet",
    "WriteTableItem",
]
