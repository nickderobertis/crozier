



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .account import Account
    from .account_record import AccountRecord
    from .account_record_directory import AccountRecordDirectory
    from .account_record_pending import AccountRecordPending
    from .account_record_record_type import AccountRecordRecordType
    from .bytes import Bytes
    from .chain_entry_record import ChainEntryRecord
    from .chain_entry_record_record_type import ChainEntryRecordRecordType
    from .chain_entry_record_value import ChainEntryRecordValue
    from .chain_record import ChainRecord
    from .chain_record_record_type import ChainRecordRecordType
    from .chain_type import ChainType
    from .error import Error
    from .error_record import ErrorRecord
    from .error_record_record_type import ErrorRecordRecordType
    from .get_query_id_chain_name_response import GetQueryIdChainNameResponse
    from .get_query_id_chain_name_response_one import GetQueryIdChainNameResponseOne
    from .get_query_id_chain_response import GetQueryIdChainResponse
    from .get_query_id_chain_response_one import GetQueryIdChainResponseOne
    from .get_query_id_chain_response_zero import GetQueryIdChainResponseZero
    from .get_query_id_data_entry_hash_response import GetQueryIdDataEntryHashResponse
    from .get_query_id_data_index_index_response import GetQueryIdDataIndexIndexResponse
    from .get_query_id_data_response import GetQueryIdDataResponse
    from .get_query_id_data_response_one import GetQueryIdDataResponseOne
    from .get_query_id_data_response_zero import GetQueryIdDataResponseZero
    from .get_query_id_directory_response import GetQueryIdDirectoryResponse
    from .get_query_id_directory_response_one import GetQueryIdDirectoryResponseOne
    from .get_query_id_directory_response_zero import GetQueryIdDirectoryResponseZero
    from .get_query_id_pending_response import GetQueryIdPendingResponse
    from .get_query_id_pending_response_one import GetQueryIdPendingResponseOne
    from .get_query_id_pending_response_zero import GetQueryIdPendingResponseZero
    from .get_query_id_response import GetQueryIdResponse
    from .get_search_id_public_key_value_request_value import GetSearchIdPublicKeyValueRequestValue
    from .hash import Hash
    from .index_entry_record import IndexEntryRecord
    from .index_entry_record_record_type import IndexEntryRecordRecordType
    from .index_entry_record_value import IndexEntryRecordValue
    from .key_record import KeyRecord
    from .key_record_entry import KeyRecordEntry
    from .key_record_record_type import KeyRecordRecordType
    from .major_block_record import MajorBlockRecord
    from .major_block_record_minor_blocks import MajorBlockRecordMinorBlocks
    from .major_block_record_record_type import MajorBlockRecordRecordType
    from .message import Message
    from .message_record import MessageRecord
    from .message_record_cause import MessageRecordCause
    from .message_record_pending import MessageRecordPending
    from .message_record_produced import MessageRecordProduced
    from .message_record_record_type import MessageRecordRecordType
    from .minor_block_record import MinorBlockRecord
    from .minor_block_record_anchored import MinorBlockRecordAnchored
    from .minor_block_record_entries import MinorBlockRecordEntries
    from .minor_block_record_record_type import MinorBlockRecordRecordType
    from .post_v3request_jsonrpc import PostV3RequestJsonrpc
    from .post_v3request_method import PostV3RequestMethod
    from .post_v3request_params import PostV3RequestParams
    from .post_v3response import PostV3Response
    from .post_v3response_jsonrpc import PostV3ResponseJsonrpc
    from .query import Query
    from .query_anchor import QueryAnchor
    from .query_anchor_query_type import QueryAnchorQueryType
    from .query_delegate import QueryDelegate
    from .query_delegate_query_type import QueryDelegateQueryType
    from .query_entry_range import QueryEntryRange
    from .query_entry_range_query_type import QueryEntryRangeQueryType
    from .query_four import QueryFour
    from .query_four_query_type import QueryFourQueryType
    from .query_hash import QueryHash
    from .query_hash_query_type import QueryHashQueryType
    from .query_one import QueryOne
    from .query_one_query_type import QueryOneQueryType
    from .query_public_key import QueryPublicKey
    from .query_public_key_hash import QueryPublicKeyHash
    from .query_public_key_hash_query_type import QueryPublicKeyHashQueryType
    from .query_public_key_query_type import QueryPublicKeyQueryType
    from .query_three import QueryThree
    from .query_three_query_type import QueryThreeQueryType
    from .query_two import QueryTwo
    from .query_two_query_type import QueryTwoQueryType
    from .query_zero import QueryZero
    from .query_zero_query_type import QueryZeroQueryType
    from .range_options import RangeOptions
    from .receipt import Receipt
    from .record import Record
    from .record_range import RecordRange
    from .record_range_record_type import RecordRangeRecordType
    from .signature import Signature
    from .signature_set_record import SignatureSetRecord
    from .signature_set_record_record_type import SignatureSetRecordRecordType
    from .signature_set_record_signatures import SignatureSetRecordSignatures
    from .signature_type import SignatureType
    from .status_code import StatusCode
    from .time import Time
    from .transaction import Transaction
    from .txid_record import TxidRecord
    from .txid_record_record_type import TxidRecordRecordType
    from .url import Url
    from .url_record import UrlRecord
    from .url_record_record_type import UrlRecordRecordType
_dynamic_imports: typing.Dict[str, str] = {
    "Account": ".account",
    "AccountRecord": ".account_record",
    "AccountRecordDirectory": ".account_record_directory",
    "AccountRecordPending": ".account_record_pending",
    "AccountRecordRecordType": ".account_record_record_type",
    "Bytes": ".bytes",
    "ChainEntryRecord": ".chain_entry_record",
    "ChainEntryRecordRecordType": ".chain_entry_record_record_type",
    "ChainEntryRecordValue": ".chain_entry_record_value",
    "ChainRecord": ".chain_record",
    "ChainRecordRecordType": ".chain_record_record_type",
    "ChainType": ".chain_type",
    "Error": ".error",
    "ErrorRecord": ".error_record",
    "ErrorRecordRecordType": ".error_record_record_type",
    "GetQueryIdChainNameResponse": ".get_query_id_chain_name_response",
    "GetQueryIdChainNameResponseOne": ".get_query_id_chain_name_response_one",
    "GetQueryIdChainResponse": ".get_query_id_chain_response",
    "GetQueryIdChainResponseOne": ".get_query_id_chain_response_one",
    "GetQueryIdChainResponseZero": ".get_query_id_chain_response_zero",
    "GetQueryIdDataEntryHashResponse": ".get_query_id_data_entry_hash_response",
    "GetQueryIdDataIndexIndexResponse": ".get_query_id_data_index_index_response",
    "GetQueryIdDataResponse": ".get_query_id_data_response",
    "GetQueryIdDataResponseOne": ".get_query_id_data_response_one",
    "GetQueryIdDataResponseZero": ".get_query_id_data_response_zero",
    "GetQueryIdDirectoryResponse": ".get_query_id_directory_response",
    "GetQueryIdDirectoryResponseOne": ".get_query_id_directory_response_one",
    "GetQueryIdDirectoryResponseZero": ".get_query_id_directory_response_zero",
    "GetQueryIdPendingResponse": ".get_query_id_pending_response",
    "GetQueryIdPendingResponseOne": ".get_query_id_pending_response_one",
    "GetQueryIdPendingResponseZero": ".get_query_id_pending_response_zero",
    "GetQueryIdResponse": ".get_query_id_response",
    "GetSearchIdPublicKeyValueRequestValue": ".get_search_id_public_key_value_request_value",
    "Hash": ".hash",
    "IndexEntryRecord": ".index_entry_record",
    "IndexEntryRecordRecordType": ".index_entry_record_record_type",
    "IndexEntryRecordValue": ".index_entry_record_value",
    "KeyRecord": ".key_record",
    "KeyRecordEntry": ".key_record_entry",
    "KeyRecordRecordType": ".key_record_record_type",
    "MajorBlockRecord": ".major_block_record",
    "MajorBlockRecordMinorBlocks": ".major_block_record_minor_blocks",
    "MajorBlockRecordRecordType": ".major_block_record_record_type",
    "Message": ".message",
    "MessageRecord": ".message_record",
    "MessageRecordCause": ".message_record_cause",
    "MessageRecordPending": ".message_record_pending",
    "MessageRecordProduced": ".message_record_produced",
    "MessageRecordRecordType": ".message_record_record_type",
    "MinorBlockRecord": ".minor_block_record",
    "MinorBlockRecordAnchored": ".minor_block_record_anchored",
    "MinorBlockRecordEntries": ".minor_block_record_entries",
    "MinorBlockRecordRecordType": ".minor_block_record_record_type",
    "PostV3RequestJsonrpc": ".post_v3request_jsonrpc",
    "PostV3RequestMethod": ".post_v3request_method",
    "PostV3RequestParams": ".post_v3request_params",
    "PostV3Response": ".post_v3response",
    "PostV3ResponseJsonrpc": ".post_v3response_jsonrpc",
    "Query": ".query",
    "QueryAnchor": ".query_anchor",
    "QueryAnchorQueryType": ".query_anchor_query_type",
    "QueryDelegate": ".query_delegate",
    "QueryDelegateQueryType": ".query_delegate_query_type",
    "QueryEntryRange": ".query_entry_range",
    "QueryEntryRangeQueryType": ".query_entry_range_query_type",
    "QueryFour": ".query_four",
    "QueryFourQueryType": ".query_four_query_type",
    "QueryHash": ".query_hash",
    "QueryHashQueryType": ".query_hash_query_type",
    "QueryOne": ".query_one",
    "QueryOneQueryType": ".query_one_query_type",
    "QueryPublicKey": ".query_public_key",
    "QueryPublicKeyHash": ".query_public_key_hash",
    "QueryPublicKeyHashQueryType": ".query_public_key_hash_query_type",
    "QueryPublicKeyQueryType": ".query_public_key_query_type",
    "QueryThree": ".query_three",
    "QueryThreeQueryType": ".query_three_query_type",
    "QueryTwo": ".query_two",
    "QueryTwoQueryType": ".query_two_query_type",
    "QueryZero": ".query_zero",
    "QueryZeroQueryType": ".query_zero_query_type",
    "RangeOptions": ".range_options",
    "Receipt": ".receipt",
    "Record": ".record",
    "RecordRange": ".record_range",
    "RecordRangeRecordType": ".record_range_record_type",
    "Signature": ".signature",
    "SignatureSetRecord": ".signature_set_record",
    "SignatureSetRecordRecordType": ".signature_set_record_record_type",
    "SignatureSetRecordSignatures": ".signature_set_record_signatures",
    "SignatureType": ".signature_type",
    "StatusCode": ".status_code",
    "Time": ".time",
    "Transaction": ".transaction",
    "TxidRecord": ".txid_record",
    "TxidRecordRecordType": ".txid_record_record_type",
    "Url": ".url",
    "UrlRecord": ".url_record",
    "UrlRecordRecordType": ".url_record_record_type",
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
    "AccountRecord",
    "AccountRecordDirectory",
    "AccountRecordPending",
    "AccountRecordRecordType",
    "Bytes",
    "ChainEntryRecord",
    "ChainEntryRecordRecordType",
    "ChainEntryRecordValue",
    "ChainRecord",
    "ChainRecordRecordType",
    "ChainType",
    "Error",
    "ErrorRecord",
    "ErrorRecordRecordType",
    "GetQueryIdChainNameResponse",
    "GetQueryIdChainNameResponseOne",
    "GetQueryIdChainResponse",
    "GetQueryIdChainResponseOne",
    "GetQueryIdChainResponseZero",
    "GetQueryIdDataEntryHashResponse",
    "GetQueryIdDataIndexIndexResponse",
    "GetQueryIdDataResponse",
    "GetQueryIdDataResponseOne",
    "GetQueryIdDataResponseZero",
    "GetQueryIdDirectoryResponse",
    "GetQueryIdDirectoryResponseOne",
    "GetQueryIdDirectoryResponseZero",
    "GetQueryIdPendingResponse",
    "GetQueryIdPendingResponseOne",
    "GetQueryIdPendingResponseZero",
    "GetQueryIdResponse",
    "GetSearchIdPublicKeyValueRequestValue",
    "Hash",
    "IndexEntryRecord",
    "IndexEntryRecordRecordType",
    "IndexEntryRecordValue",
    "KeyRecord",
    "KeyRecordEntry",
    "KeyRecordRecordType",
    "MajorBlockRecord",
    "MajorBlockRecordMinorBlocks",
    "MajorBlockRecordRecordType",
    "Message",
    "MessageRecord",
    "MessageRecordCause",
    "MessageRecordPending",
    "MessageRecordProduced",
    "MessageRecordRecordType",
    "MinorBlockRecord",
    "MinorBlockRecordAnchored",
    "MinorBlockRecordEntries",
    "MinorBlockRecordRecordType",
    "PostV3RequestJsonrpc",
    "PostV3RequestMethod",
    "PostV3RequestParams",
    "PostV3Response",
    "PostV3ResponseJsonrpc",
    "Query",
    "QueryAnchor",
    "QueryAnchorQueryType",
    "QueryDelegate",
    "QueryDelegateQueryType",
    "QueryEntryRange",
    "QueryEntryRangeQueryType",
    "QueryFour",
    "QueryFourQueryType",
    "QueryHash",
    "QueryHashQueryType",
    "QueryOne",
    "QueryOneQueryType",
    "QueryPublicKey",
    "QueryPublicKeyHash",
    "QueryPublicKeyHashQueryType",
    "QueryPublicKeyQueryType",
    "QueryThree",
    "QueryThreeQueryType",
    "QueryTwo",
    "QueryTwoQueryType",
    "QueryZero",
    "QueryZeroQueryType",
    "RangeOptions",
    "Receipt",
    "Record",
    "RecordRange",
    "RecordRangeRecordType",
    "Signature",
    "SignatureSetRecord",
    "SignatureSetRecordRecordType",
    "SignatureSetRecordSignatures",
    "SignatureType",
    "StatusCode",
    "Time",
    "Transaction",
    "TxidRecord",
    "TxidRecordRecordType",
    "Url",
    "UrlRecord",
    "UrlRecordRecordType",
]
