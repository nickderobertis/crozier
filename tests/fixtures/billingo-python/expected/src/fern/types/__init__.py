



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .address import Address
    from .bank_account import BankAccount
    from .bank_account_list import BankAccountList
    from .category import Category
    from .check_tax_number_message import CheckTaxNumberMessage
    from .client_error import ClientError
    from .client_error_response import ClientErrorResponse
    from .conversation_rate import ConversationRate
    from .correction_type import CorrectionType
    from .country import Country
    from .currency import Currency
    from .date_type import DateType
    from .discount import Discount
    from .discount_type import DiscountType
    from .document import Document
    from .document_ancestor import DocumentAncestor
    from .document_bank_account import DocumentBankAccount
    from .document_block import DocumentBlock
    from .document_block_list import DocumentBlockList
    from .document_block_type import DocumentBlockType
    from .document_export_filter_extra import DocumentExportFilterExtra
    from .document_export_id import DocumentExportId
    from .document_export_other_options import DocumentExportOtherOptions
    from .document_export_query_type import DocumentExportQueryType
    from .document_export_sort_by import DocumentExportSortBy
    from .document_export_status import DocumentExportStatus
    from .document_export_status_state import DocumentExportStatusState
    from .document_export_type import DocumentExportType
    from .document_form import DocumentForm
    from .document_format import DocumentFormat
    from .document_insert import DocumentInsert
    from .document_insert_items_item import DocumentInsertItemsItem
    from .document_insert_type import DocumentInsertType
    from .document_item import DocumentItem
    from .document_item_data import DocumentItemData
    from .document_language import DocumentLanguage
    from .document_list import DocumentList
    from .document_notification_status import DocumentNotificationStatus
    from .document_organization import DocumentOrganization
    from .document_partner import DocumentPartner
    from .document_product_data import DocumentProductData
    from .document_public_url import DocumentPublicUrl
    from .document_settings import DocumentSettings
    from .document_summary import DocumentSummary
    from .document_type import DocumentType
    from .document_vat_rate_summary import DocumentVatRateSummary
    from .entitlement import Entitlement
    from .feature import Feature
    from .id import Id
    from .ledger_number_information import LedgerNumberInformation
    from .online_payment import OnlinePayment
    from .online_szamla_status import OnlineSzamlaStatus
    from .online_szamla_status_enum import OnlineSzamlaStatusEnum
    from .online_szamla_status_message import OnlineSzamlaStatusMessage
    from .organization_data import OrganizationData
    from .partner import Partner
    from .partner_custom_billing_settings import PartnerCustomBillingSettings
    from .partner_list import PartnerList
    from .partner_tax_type import PartnerTaxType
    from .payment_history import PaymentHistory
    from .payment_method import PaymentMethod
    from .payment_status import PaymentStatus
    from .payment_status_spending import PaymentStatusSpending
    from .product import Product
    from .product_list import ProductList
    from .receipt_insert import ReceiptInsert
    from .receipt_insert_items_item import ReceiptInsertItemsItem
    from .receipt_item_data import ReceiptItemData
    from .receipt_product_data import ReceiptProductData
    from .round import Round
    from .send_document import SendDocument
    from .server_error_body import ServerErrorBody
    from .server_error_response import ServerErrorResponse
    from .server_time import ServerTime
    from .source import Source
    from .spending import Spending
    from .spending_list import SpendingList
    from .spending_list_item import SpendingListItem
    from .spending_partner import SpendingPartner
    from .spending_payment_method import SpendingPaymentMethod
    from .spending_save import SpendingSave
    from .subscription import Subscription
    from .subscription_error_response import SubscriptionErrorResponse
    from .tax_number import TaxNumber
    from .too_many_requests_response import TooManyRequestsResponse
    from .unit_price_type import UnitPriceType
    from .validation_error import ValidationError
    from .validation_error_response import ValidationErrorResponse
    from .vat import Vat
_dynamic_imports: typing.Dict[str, str] = {
    "Address": ".address",
    "BankAccount": ".bank_account",
    "BankAccountList": ".bank_account_list",
    "Category": ".category",
    "CheckTaxNumberMessage": ".check_tax_number_message",
    "ClientError": ".client_error",
    "ClientErrorResponse": ".client_error_response",
    "ConversationRate": ".conversation_rate",
    "CorrectionType": ".correction_type",
    "Country": ".country",
    "Currency": ".currency",
    "DateType": ".date_type",
    "Discount": ".discount",
    "DiscountType": ".discount_type",
    "Document": ".document",
    "DocumentAncestor": ".document_ancestor",
    "DocumentBankAccount": ".document_bank_account",
    "DocumentBlock": ".document_block",
    "DocumentBlockList": ".document_block_list",
    "DocumentBlockType": ".document_block_type",
    "DocumentExportFilterExtra": ".document_export_filter_extra",
    "DocumentExportId": ".document_export_id",
    "DocumentExportOtherOptions": ".document_export_other_options",
    "DocumentExportQueryType": ".document_export_query_type",
    "DocumentExportSortBy": ".document_export_sort_by",
    "DocumentExportStatus": ".document_export_status",
    "DocumentExportStatusState": ".document_export_status_state",
    "DocumentExportType": ".document_export_type",
    "DocumentForm": ".document_form",
    "DocumentFormat": ".document_format",
    "DocumentInsert": ".document_insert",
    "DocumentInsertItemsItem": ".document_insert_items_item",
    "DocumentInsertType": ".document_insert_type",
    "DocumentItem": ".document_item",
    "DocumentItemData": ".document_item_data",
    "DocumentLanguage": ".document_language",
    "DocumentList": ".document_list",
    "DocumentNotificationStatus": ".document_notification_status",
    "DocumentOrganization": ".document_organization",
    "DocumentPartner": ".document_partner",
    "DocumentProductData": ".document_product_data",
    "DocumentPublicUrl": ".document_public_url",
    "DocumentSettings": ".document_settings",
    "DocumentSummary": ".document_summary",
    "DocumentType": ".document_type",
    "DocumentVatRateSummary": ".document_vat_rate_summary",
    "Entitlement": ".entitlement",
    "Feature": ".feature",
    "Id": ".id",
    "LedgerNumberInformation": ".ledger_number_information",
    "OnlinePayment": ".online_payment",
    "OnlineSzamlaStatus": ".online_szamla_status",
    "OnlineSzamlaStatusEnum": ".online_szamla_status_enum",
    "OnlineSzamlaStatusMessage": ".online_szamla_status_message",
    "OrganizationData": ".organization_data",
    "Partner": ".partner",
    "PartnerCustomBillingSettings": ".partner_custom_billing_settings",
    "PartnerList": ".partner_list",
    "PartnerTaxType": ".partner_tax_type",
    "PaymentHistory": ".payment_history",
    "PaymentMethod": ".payment_method",
    "PaymentStatus": ".payment_status",
    "PaymentStatusSpending": ".payment_status_spending",
    "Product": ".product",
    "ProductList": ".product_list",
    "ReceiptInsert": ".receipt_insert",
    "ReceiptInsertItemsItem": ".receipt_insert_items_item",
    "ReceiptItemData": ".receipt_item_data",
    "ReceiptProductData": ".receipt_product_data",
    "Round": ".round",
    "SendDocument": ".send_document",
    "ServerErrorBody": ".server_error_body",
    "ServerErrorResponse": ".server_error_response",
    "ServerTime": ".server_time",
    "Source": ".source",
    "Spending": ".spending",
    "SpendingList": ".spending_list",
    "SpendingListItem": ".spending_list_item",
    "SpendingPartner": ".spending_partner",
    "SpendingPaymentMethod": ".spending_payment_method",
    "SpendingSave": ".spending_save",
    "Subscription": ".subscription",
    "SubscriptionErrorResponse": ".subscription_error_response",
    "TaxNumber": ".tax_number",
    "TooManyRequestsResponse": ".too_many_requests_response",
    "UnitPriceType": ".unit_price_type",
    "ValidationError": ".validation_error",
    "ValidationErrorResponse": ".validation_error_response",
    "Vat": ".vat",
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
    "BankAccount",
    "BankAccountList",
    "Category",
    "CheckTaxNumberMessage",
    "ClientError",
    "ClientErrorResponse",
    "ConversationRate",
    "CorrectionType",
    "Country",
    "Currency",
    "DateType",
    "Discount",
    "DiscountType",
    "Document",
    "DocumentAncestor",
    "DocumentBankAccount",
    "DocumentBlock",
    "DocumentBlockList",
    "DocumentBlockType",
    "DocumentExportFilterExtra",
    "DocumentExportId",
    "DocumentExportOtherOptions",
    "DocumentExportQueryType",
    "DocumentExportSortBy",
    "DocumentExportStatus",
    "DocumentExportStatusState",
    "DocumentExportType",
    "DocumentForm",
    "DocumentFormat",
    "DocumentInsert",
    "DocumentInsertItemsItem",
    "DocumentInsertType",
    "DocumentItem",
    "DocumentItemData",
    "DocumentLanguage",
    "DocumentList",
    "DocumentNotificationStatus",
    "DocumentOrganization",
    "DocumentPartner",
    "DocumentProductData",
    "DocumentPublicUrl",
    "DocumentSettings",
    "DocumentSummary",
    "DocumentType",
    "DocumentVatRateSummary",
    "Entitlement",
    "Feature",
    "Id",
    "LedgerNumberInformation",
    "OnlinePayment",
    "OnlineSzamlaStatus",
    "OnlineSzamlaStatusEnum",
    "OnlineSzamlaStatusMessage",
    "OrganizationData",
    "Partner",
    "PartnerCustomBillingSettings",
    "PartnerList",
    "PartnerTaxType",
    "PaymentHistory",
    "PaymentMethod",
    "PaymentStatus",
    "PaymentStatusSpending",
    "Product",
    "ProductList",
    "ReceiptInsert",
    "ReceiptInsertItemsItem",
    "ReceiptItemData",
    "ReceiptProductData",
    "Round",
    "SendDocument",
    "ServerErrorBody",
    "ServerErrorResponse",
    "ServerTime",
    "Source",
    "Spending",
    "SpendingList",
    "SpendingListItem",
    "SpendingPartner",
    "SpendingPaymentMethod",
    "SpendingSave",
    "Subscription",
    "SubscriptionErrorResponse",
    "TaxNumber",
    "TooManyRequestsResponse",
    "UnitPriceType",
    "ValidationError",
    "ValidationErrorResponse",
    "Vat",
]
