



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .amount import Amount
    from .customer import Customer
    from .error import Error
    from .fee_description import FeeDescription
    from .fee_details import FeeDetails
    from .get_customer_response import GetCustomerResponse
    from .get_customer_response_status import GetCustomerResponseStatus
    from .memo_type import MemoType
    from .put_customer_multipart_request import PutCustomerMultipartRequest
    from .put_customer_multipart_request_memo_type import PutCustomerMultipartRequestMemoType
    from .quote import Quote
    from .rate_fee_detail_response import RateFeeDetailResponse
    from .rate_fee_response import RateFeeResponse
    from .rate_response import RateResponse
    from .rate_response_rate import RateResponseRate
    from .refunds import Refunds
    from .refunds_payments_item import RefundsPaymentsItem
    from .refunds_payments_item_id_type import RefundsPaymentsItemIdType
    from .status_sep24 import StatusSep24
    from .status_sep31 import StatusSep31
    from .stellar_id import StellarId
    from .stellar_transaction import StellarTransaction
    from .stellar_transaction_memo_type import StellarTransactionMemoType
    from .stellar_transaction_payments_item import StellarTransactionPaymentsItem
    from .stellar_transaction_payments_item_payment_type import StellarTransactionPaymentsItemPaymentType
    from .transaction_sep24 import TransactionSep24
    from .transaction_sep24customers import TransactionSep24Customers
    from .transaction_sep24kind import TransactionSep24Kind
    from .transaction_sep31 import TransactionSep31
    from .transaction_sep31customers import TransactionSep31Customers
    from .transaction_sep31kind import TransactionSep31Kind
_dynamic_imports: typing.Dict[str, str] = {
    "Amount": ".amount",
    "Customer": ".customer",
    "Error": ".error",
    "FeeDescription": ".fee_description",
    "FeeDetails": ".fee_details",
    "GetCustomerResponse": ".get_customer_response",
    "GetCustomerResponseStatus": ".get_customer_response_status",
    "MemoType": ".memo_type",
    "PutCustomerMultipartRequest": ".put_customer_multipart_request",
    "PutCustomerMultipartRequestMemoType": ".put_customer_multipart_request_memo_type",
    "Quote": ".quote",
    "RateFeeDetailResponse": ".rate_fee_detail_response",
    "RateFeeResponse": ".rate_fee_response",
    "RateResponse": ".rate_response",
    "RateResponseRate": ".rate_response_rate",
    "Refunds": ".refunds",
    "RefundsPaymentsItem": ".refunds_payments_item",
    "RefundsPaymentsItemIdType": ".refunds_payments_item_id_type",
    "StatusSep24": ".status_sep24",
    "StatusSep31": ".status_sep31",
    "StellarId": ".stellar_id",
    "StellarTransaction": ".stellar_transaction",
    "StellarTransactionMemoType": ".stellar_transaction_memo_type",
    "StellarTransactionPaymentsItem": ".stellar_transaction_payments_item",
    "StellarTransactionPaymentsItemPaymentType": ".stellar_transaction_payments_item_payment_type",
    "TransactionSep24": ".transaction_sep24",
    "TransactionSep24Customers": ".transaction_sep24customers",
    "TransactionSep24Kind": ".transaction_sep24kind",
    "TransactionSep31": ".transaction_sep31",
    "TransactionSep31Customers": ".transaction_sep31customers",
    "TransactionSep31Kind": ".transaction_sep31kind",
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
    "Amount",
    "Customer",
    "Error",
    "FeeDescription",
    "FeeDetails",
    "GetCustomerResponse",
    "GetCustomerResponseStatus",
    "MemoType",
    "PutCustomerMultipartRequest",
    "PutCustomerMultipartRequestMemoType",
    "Quote",
    "RateFeeDetailResponse",
    "RateFeeResponse",
    "RateResponse",
    "RateResponseRate",
    "Refunds",
    "RefundsPaymentsItem",
    "RefundsPaymentsItemIdType",
    "StatusSep24",
    "StatusSep31",
    "StellarId",
    "StellarTransaction",
    "StellarTransactionMemoType",
    "StellarTransactionPaymentsItem",
    "StellarTransactionPaymentsItemPaymentType",
    "TransactionSep24",
    "TransactionSep24Customers",
    "TransactionSep24Kind",
    "TransactionSep31",
    "TransactionSep31Customers",
    "TransactionSep31Kind",
]
