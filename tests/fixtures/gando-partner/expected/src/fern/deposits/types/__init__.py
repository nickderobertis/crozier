



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .deposits_cancel_response import DepositsCancelResponse
    from .deposits_cancel_response_data import DepositsCancelResponseData
    from .deposits_capture_response import DepositsCaptureResponse
    from .deposits_capture_response_data import DepositsCaptureResponseData
    from .deposits_create_response import DepositsCreateResponse
    from .deposits_create_response_data import DepositsCreateResponseData
    from .deposits_create_response_data_status import DepositsCreateResponseDataStatus
    from .deposits_delete_response import DepositsDeleteResponse
    from .deposits_delete_response_message import DepositsDeleteResponseMessage
    from .deposits_get_capture_response import DepositsGetCaptureResponse
    from .deposits_get_capture_response_data import DepositsGetCaptureResponseData
    from .deposits_get_payment_method_response import DepositsGetPaymentMethodResponse
    from .deposits_get_payment_method_response_data import DepositsGetPaymentMethodResponseData
    from .deposits_list_request_include_counts import DepositsListRequestIncludeCounts
    from .deposits_list_request_sort_by import DepositsListRequestSortBy
    from .deposits_list_request_sort_order import DepositsListRequestSortOrder
    from .deposits_list_request_status_item import DepositsListRequestStatusItem
    from .deposits_list_response import DepositsListResponse
    from .deposits_list_response_data import DepositsListResponseData
    from .deposits_list_response_data_counts import DepositsListResponseDataCounts
    from .deposits_list_response_data_items_item import DepositsListResponseDataItemsItem
    from .deposits_list_response_data_items_item_currency import DepositsListResponseDataItemsItemCurrency
    from .deposits_list_response_data_items_item_status import DepositsListResponseDataItemsItemStatus
    from .deposits_retrieve_response import DepositsRetrieveResponse
    from .deposits_retrieve_response_data import DepositsRetrieveResponseData
    from .deposits_retrieve_response_data_currency import DepositsRetrieveResponseDataCurrency
    from .deposits_retrieve_response_data_status import DepositsRetrieveResponseDataStatus
    from .deposits_send_deposit_mail_response import DepositsSendDepositMailResponse
    from .deposits_send_deposit_mail_response_data import DepositsSendDepositMailResponseData
    from .deposits_send_emails_response import DepositsSendEmailsResponse
    from .deposits_send_emails_response_data import DepositsSendEmailsResponseData
    from .deposits_send_emails_response_data_results_item import DepositsSendEmailsResponseDataResultsItem
    from .deposits_update_request_action import DepositsUpdateRequestAction
    from .deposits_update_response import DepositsUpdateResponse
    from .deposits_update_response_data import DepositsUpdateResponseData
_dynamic_imports: typing.Dict[str, str] = {
    "DepositsCancelResponse": ".deposits_cancel_response",
    "DepositsCancelResponseData": ".deposits_cancel_response_data",
    "DepositsCaptureResponse": ".deposits_capture_response",
    "DepositsCaptureResponseData": ".deposits_capture_response_data",
    "DepositsCreateResponse": ".deposits_create_response",
    "DepositsCreateResponseData": ".deposits_create_response_data",
    "DepositsCreateResponseDataStatus": ".deposits_create_response_data_status",
    "DepositsDeleteResponse": ".deposits_delete_response",
    "DepositsDeleteResponseMessage": ".deposits_delete_response_message",
    "DepositsGetCaptureResponse": ".deposits_get_capture_response",
    "DepositsGetCaptureResponseData": ".deposits_get_capture_response_data",
    "DepositsGetPaymentMethodResponse": ".deposits_get_payment_method_response",
    "DepositsGetPaymentMethodResponseData": ".deposits_get_payment_method_response_data",
    "DepositsListRequestIncludeCounts": ".deposits_list_request_include_counts",
    "DepositsListRequestSortBy": ".deposits_list_request_sort_by",
    "DepositsListRequestSortOrder": ".deposits_list_request_sort_order",
    "DepositsListRequestStatusItem": ".deposits_list_request_status_item",
    "DepositsListResponse": ".deposits_list_response",
    "DepositsListResponseData": ".deposits_list_response_data",
    "DepositsListResponseDataCounts": ".deposits_list_response_data_counts",
    "DepositsListResponseDataItemsItem": ".deposits_list_response_data_items_item",
    "DepositsListResponseDataItemsItemCurrency": ".deposits_list_response_data_items_item_currency",
    "DepositsListResponseDataItemsItemStatus": ".deposits_list_response_data_items_item_status",
    "DepositsRetrieveResponse": ".deposits_retrieve_response",
    "DepositsRetrieveResponseData": ".deposits_retrieve_response_data",
    "DepositsRetrieveResponseDataCurrency": ".deposits_retrieve_response_data_currency",
    "DepositsRetrieveResponseDataStatus": ".deposits_retrieve_response_data_status",
    "DepositsSendDepositMailResponse": ".deposits_send_deposit_mail_response",
    "DepositsSendDepositMailResponseData": ".deposits_send_deposit_mail_response_data",
    "DepositsSendEmailsResponse": ".deposits_send_emails_response",
    "DepositsSendEmailsResponseData": ".deposits_send_emails_response_data",
    "DepositsSendEmailsResponseDataResultsItem": ".deposits_send_emails_response_data_results_item",
    "DepositsUpdateRequestAction": ".deposits_update_request_action",
    "DepositsUpdateResponse": ".deposits_update_response",
    "DepositsUpdateResponseData": ".deposits_update_response_data",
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
    "DepositsCancelResponse",
    "DepositsCancelResponseData",
    "DepositsCaptureResponse",
    "DepositsCaptureResponseData",
    "DepositsCreateResponse",
    "DepositsCreateResponseData",
    "DepositsCreateResponseDataStatus",
    "DepositsDeleteResponse",
    "DepositsDeleteResponseMessage",
    "DepositsGetCaptureResponse",
    "DepositsGetCaptureResponseData",
    "DepositsGetPaymentMethodResponse",
    "DepositsGetPaymentMethodResponseData",
    "DepositsListRequestIncludeCounts",
    "DepositsListRequestSortBy",
    "DepositsListRequestSortOrder",
    "DepositsListRequestStatusItem",
    "DepositsListResponse",
    "DepositsListResponseData",
    "DepositsListResponseDataCounts",
    "DepositsListResponseDataItemsItem",
    "DepositsListResponseDataItemsItemCurrency",
    "DepositsListResponseDataItemsItemStatus",
    "DepositsRetrieveResponse",
    "DepositsRetrieveResponseData",
    "DepositsRetrieveResponseDataCurrency",
    "DepositsRetrieveResponseDataStatus",
    "DepositsSendDepositMailResponse",
    "DepositsSendDepositMailResponseData",
    "DepositsSendEmailsResponse",
    "DepositsSendEmailsResponseData",
    "DepositsSendEmailsResponseDataResultsItem",
    "DepositsUpdateRequestAction",
    "DepositsUpdateResponse",
    "DepositsUpdateResponseData",
]
