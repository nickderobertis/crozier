



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .account_id import AccountId
    from .address import Address
    from .auction_info import AuctionInfo
    from .balance_detail import BalanceDetail
    from .balance_detail_list import BalanceDetailList
    from .balances_response import BalancesResponse
    from .cart_info import CartInfo
    from .checkout_option import CheckoutOption
    from .checkout_option_list import CheckoutOptionList
    from .country_code import CountryCode
    from .currency_code import CurrencyCode
    from .date_time import DateTime
    from .email_address import EmailAddress
    from .error400 import Error400
    from .error400message import Error400Message
    from .error400name import Error400Name
    from .error401 import Error401
    from .error401message import Error401Message
    from .error403 import Error403
    from .error403message import Error403Message
    from .error403name import Error403Name
    from .error404 import Error404
    from .error404message import Error404Message
    from .error409 import Error409
    from .error409message import Error409Message
    from .error415 import Error415
    from .error415message import Error415Message
    from .error422 import Error422
    from .error422message import Error422Message
    from .error500 import Error500
    from .error500message import Error500Message
    from .error500name import Error500Name
    from .error503 import Error503
    from .error503message import Error503Message
    from .error_default import (
        ErrorDefault,
        ErrorDefault_AuthenticationFailure,
        ErrorDefault_InternalServerError,
        ErrorDefault_InvalidRequest,
        ErrorDefault_NotAuthorized,
        ErrorDefault_ResourceConflict,
        ErrorDefault_ResourceNotFound,
        ErrorDefault_ServiceUnavailable,
        ErrorDefault_UnprocessableEntity,
        ErrorDefault_UnsupportedMediaType,
    )
    from .error_details import ErrorDetails
    from .error_link_description import ErrorLinkDescription
    from .error_link_description_method import ErrorLinkDescriptionMethod
    from .error_location import ErrorLocation
    from .incentive_detail import IncentiveDetail
    from .incentive_detail_list import IncentiveDetailList
    from .incentive_info import IncentiveInfo
    from .item_detail import ItemDetail
    from .item_detail_list import ItemDetailList
    from .item_detail_tax_amount import ItemDetailTaxAmount
    from .item_detail_tax_amount_list import ItemDetailTaxAmountList
    from .link_description import LinkDescription
    from .link_description_list import LinkDescriptionList
    from .link_description_method import LinkDescriptionMethod
    from .money import Money
    from .name import Name
    from .oauth_scope import OauthScope
    from .payer_info import PayerInfo
    from .percentage import Percentage
    from .phone import Phone
    from .search_response import SearchResponse
    from .shipping_info import ShippingInfo
    from .store_info import StoreInfo
    from .transaction_detail import TransactionDetail
    from .transaction_detail_list import TransactionDetailList
    from .transaction_info import TransactionInfo
    from .transaction_info_paypal_reference_id_type import TransactionInfoPaypalReferenceIdType
_dynamic_imports: typing.Dict[str, str] = {
    "AccountId": ".account_id",
    "Address": ".address",
    "AuctionInfo": ".auction_info",
    "BalanceDetail": ".balance_detail",
    "BalanceDetailList": ".balance_detail_list",
    "BalancesResponse": ".balances_response",
    "CartInfo": ".cart_info",
    "CheckoutOption": ".checkout_option",
    "CheckoutOptionList": ".checkout_option_list",
    "CountryCode": ".country_code",
    "CurrencyCode": ".currency_code",
    "DateTime": ".date_time",
    "EmailAddress": ".email_address",
    "Error400": ".error400",
    "Error400Message": ".error400message",
    "Error400Name": ".error400name",
    "Error401": ".error401",
    "Error401Message": ".error401message",
    "Error403": ".error403",
    "Error403Message": ".error403message",
    "Error403Name": ".error403name",
    "Error404": ".error404",
    "Error404Message": ".error404message",
    "Error409": ".error409",
    "Error409Message": ".error409message",
    "Error415": ".error415",
    "Error415Message": ".error415message",
    "Error422": ".error422",
    "Error422Message": ".error422message",
    "Error500": ".error500",
    "Error500Message": ".error500message",
    "Error500Name": ".error500name",
    "Error503": ".error503",
    "Error503Message": ".error503message",
    "ErrorDefault": ".error_default",
    "ErrorDefault_AuthenticationFailure": ".error_default",
    "ErrorDefault_InternalServerError": ".error_default",
    "ErrorDefault_InvalidRequest": ".error_default",
    "ErrorDefault_NotAuthorized": ".error_default",
    "ErrorDefault_ResourceConflict": ".error_default",
    "ErrorDefault_ResourceNotFound": ".error_default",
    "ErrorDefault_ServiceUnavailable": ".error_default",
    "ErrorDefault_UnprocessableEntity": ".error_default",
    "ErrorDefault_UnsupportedMediaType": ".error_default",
    "ErrorDetails": ".error_details",
    "ErrorLinkDescription": ".error_link_description",
    "ErrorLinkDescriptionMethod": ".error_link_description_method",
    "ErrorLocation": ".error_location",
    "IncentiveDetail": ".incentive_detail",
    "IncentiveDetailList": ".incentive_detail_list",
    "IncentiveInfo": ".incentive_info",
    "ItemDetail": ".item_detail",
    "ItemDetailList": ".item_detail_list",
    "ItemDetailTaxAmount": ".item_detail_tax_amount",
    "ItemDetailTaxAmountList": ".item_detail_tax_amount_list",
    "LinkDescription": ".link_description",
    "LinkDescriptionList": ".link_description_list",
    "LinkDescriptionMethod": ".link_description_method",
    "Money": ".money",
    "Name": ".name",
    "OauthScope": ".oauth_scope",
    "PayerInfo": ".payer_info",
    "Percentage": ".percentage",
    "Phone": ".phone",
    "SearchResponse": ".search_response",
    "ShippingInfo": ".shipping_info",
    "StoreInfo": ".store_info",
    "TransactionDetail": ".transaction_detail",
    "TransactionDetailList": ".transaction_detail_list",
    "TransactionInfo": ".transaction_info",
    "TransactionInfoPaypalReferenceIdType": ".transaction_info_paypal_reference_id_type",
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
    "AccountId",
    "Address",
    "AuctionInfo",
    "BalanceDetail",
    "BalanceDetailList",
    "BalancesResponse",
    "CartInfo",
    "CheckoutOption",
    "CheckoutOptionList",
    "CountryCode",
    "CurrencyCode",
    "DateTime",
    "EmailAddress",
    "Error400",
    "Error400Message",
    "Error400Name",
    "Error401",
    "Error401Message",
    "Error403",
    "Error403Message",
    "Error403Name",
    "Error404",
    "Error404Message",
    "Error409",
    "Error409Message",
    "Error415",
    "Error415Message",
    "Error422",
    "Error422Message",
    "Error500",
    "Error500Message",
    "Error500Name",
    "Error503",
    "Error503Message",
    "ErrorDefault",
    "ErrorDefault_AuthenticationFailure",
    "ErrorDefault_InternalServerError",
    "ErrorDefault_InvalidRequest",
    "ErrorDefault_NotAuthorized",
    "ErrorDefault_ResourceConflict",
    "ErrorDefault_ResourceNotFound",
    "ErrorDefault_ServiceUnavailable",
    "ErrorDefault_UnprocessableEntity",
    "ErrorDefault_UnsupportedMediaType",
    "ErrorDetails",
    "ErrorLinkDescription",
    "ErrorLinkDescriptionMethod",
    "ErrorLocation",
    "IncentiveDetail",
    "IncentiveDetailList",
    "IncentiveInfo",
    "ItemDetail",
    "ItemDetailList",
    "ItemDetailTaxAmount",
    "ItemDetailTaxAmountList",
    "LinkDescription",
    "LinkDescriptionList",
    "LinkDescriptionMethod",
    "Money",
    "Name",
    "OauthScope",
    "PayerInfo",
    "Percentage",
    "Phone",
    "SearchResponse",
    "ShippingInfo",
    "StoreInfo",
    "TransactionDetail",
    "TransactionDetailList",
    "TransactionInfo",
    "TransactionInfoPaypalReferenceIdType",
]
