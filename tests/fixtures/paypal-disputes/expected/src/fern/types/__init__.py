



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .accept_claim_response_options import AcceptClaimResponseOptions
    from .accept_claim_type import AcceptClaimType
    from .accept_claim_type_list import AcceptClaimTypeList
    from .acknowledge_return_item_response_options import AcknowledgeReturnItemResponseOptions
    from .acknowledgement_type import AcknowledgementType
    from .acknowledgement_type_list import AcknowledgementTypeList
    from .action_info import ActionInfo
    from .action_info_action import ActionInfoAction
    from .address_details import AddressDetails
    from .address_portable import AddressPortable
    from .adjudication import Adjudication
    from .adjudication_list import AdjudicationList
    from .adjudication_reason import AdjudicationReason
    from .adjudication_type import AdjudicationType
    from .agreed_refund_details import AgreedRefundDetails
    from .allowed_response_options import AllowedResponseOptions
    from .billing_disputes_properties import BillingDisputesProperties
    from .buyer import Buyer
    from .buyer_escalation_reason import BuyerEscalationReason
    from .canceled_recurring_billing import CanceledRecurringBilling
    from .cancellation_details import CancellationDetails
    from .cancellation_details_cancellation_mode import CancellationDetailsCancellationMode
    from .communication_details import CommunicationDetails
    from .country_code import CountryCode
    from .credit_not_processed import CreditNotProcessed
    from .credit_not_processed_issue_type import CreditNotProcessedIssueType
    from .cryptocurrency import Cryptocurrency
    from .cryptocurrency_decimals import CryptocurrencyDecimals
    from .cryptocurrency_quantity import CryptocurrencyQuantity
    from .cryptocurrency_subunits_quantity import CryptocurrencySubunitsQuantity
    from .cryptocurrency_symbol import CryptocurrencySymbol
    from .currency_code import CurrencyCode
    from .date_time import DateTime
    from .definitions_document_list import DefinitionsDocumentList
    from .definitions_link_description_list import DefinitionsLinkDescriptionList
    from .definitions_sub_reasons import DefinitionsSubReasons
    from .definitions_sub_reasons_list import DefinitionsSubReasonsList
    from .dispute import Dispute
    from .dispute_channel import DisputeChannel
    from .dispute_info import DisputeInfo
    from .dispute_info_list import DisputeInfoList
    from .dispute_lifecycle_stage import DisputeLifecycleStage
    from .dispute_outcome import DisputeOutcome
    from .dispute_outcome_outcome_code import DisputeOutcomeOutcomeCode
    from .dispute_reason import DisputeReason
    from .dispute_search import DisputeSearch
    from .dispute_source import DisputeSource
    from .dispute_state import DisputeState
    from .document import Document
    from .document_list import DocumentList
    from .duplicate_transaction import DuplicateTransaction
    from .email_address import EmailAddress
    from .error import Error
    from .error400 import Error400
    from .error400message import Error400Message
    from .error401 import Error401
    from .error401message import Error401Message
    from .error403 import Error403
    from .error403message import Error403Message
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
    from .error_details2 import ErrorDetails2
    from .error_details_list import ErrorDetailsList
    from .error_link_description import ErrorLinkDescription
    from .error_link_description_method import ErrorLinkDescriptionMethod
    from .error_location import ErrorLocation
    from .escalate_response import EscalateResponse
    from .evidence import Evidence
    from .evidence_evidence_type import EvidenceEvidenceType
    from .evidence_info import EvidenceInfo
    from .evidence_list import EvidenceList
    from .evidence_source import EvidenceSource
    from .extensions import Extensions
    from .extensions_billing_dispute_properties import ExtensionsBillingDisputeProperties
    from .extensions_merchandize_dispute_properties import ExtensionsMerchandizeDisputeProperties
    from .extensions_merchandize_dispute_properties_issue_type import ExtensionsMerchandizeDisputePropertiesIssueType
    from .fee_policy import FeePolicy
    from .fund_movement import FundMovement
    from .fund_movement_list import FundMovementList
    from .fund_movement_party import FundMovementParty
    from .fund_movement_reason import FundMovementReason
    from .fund_movement_type import FundMovementType
    from .incorrect_transaction_amount import IncorrectTransactionAmount
    from .item_agreed_refund_details import ItemAgreedRefundDetails
    from .item_booking_details import ItemBookingDetails
    from .item_cancellation_details import ItemCancellationDetails
    from .item_digital_download_details import ItemDigitalDownloadDetails
    from .item_info import ItemInfo
    from .item_info_list import ItemInfoList
    from .item_product_details import ItemProductDetails
    from .item_service_details import ItemServiceDetails
    from .item_type import ItemType
    from .link_description import LinkDescription
    from .link_description_list import LinkDescriptionList
    from .link_description_method import LinkDescriptionMethod
    from .make_offer_response_options import MakeOfferResponseOptions
    from .merchandize_dispute_properties import MerchandizeDisputeProperties
    from .merchandize_dispute_properties_issue_type import MerchandizeDisputePropertiesIssueType
    from .merchant_contacted_mode import MerchantContactedMode
    from .merchant_contacted_outcome import MerchantContactedOutcome
    from .message import Message
    from .message_list import MessageList
    from .message_posted_by import MessagePostedBy
    from .money import Money
    from .money_movement import MoneyMovement
    from .money_movement_affected_party import MoneyMovementAffectedParty
    from .money_movement_list import MoneyMovementList
    from .money_movement_reason import MoneyMovementReason
    from .money_movement_type import MoneyMovementType
    from .oauth_scope import OauthScope
    from .offer import Offer
    from .offer_history import OfferHistory
    from .offer_history_actor import OfferHistoryActor
    from .offer_history_event_type import OfferHistoryEventType
    from .offer_history_list import OfferHistoryList
    from .offer_type import OfferType
    from .offer_type_list import OfferTypeList
    from .patch import Patch
    from .patch_op import PatchOp
    from .patch_request import PatchRequest
    from .payment_by_other_means import PaymentByOtherMeans
    from .payment_by_other_means_payment_method import PaymentByOtherMeansPaymentMethod
    from .payment_processor import PaymentProcessor
    from .product_details import ProductDetails
    from .product_details_product_received import ProductDetailsProductReceived
    from .refund_details import RefundDetails
    from .refund_ids import RefundIds
    from .refund_ids_list import RefundIdsList
    from .return_details import ReturnDetails
    from .return_details_mode import ReturnDetailsMode
    from .seller import Seller
    from .service_details import ServiceDetails
    from .service_details_service_started import ServiceDetailsServiceStarted
    from .status import Status
    from .sub_reasons import SubReasons
    from .sub_reasons_list import SubReasonsList
    from .subsequent_action import SubsequentAction
    from .supporting_info import SupportingInfo
    from .supporting_info_definitions_document_list import SupportingInfoDefinitionsDocumentList
    from .supporting_info_list import SupportingInfoList
    from .supporting_info_source import SupportingInfoSource
    from .tracking_info import TrackingInfo
    from .tracking_info_carrier_name import TrackingInfoCarrierName
    from .tracking_info_list import TrackingInfoList
    from .transaction_info import TransactionInfo
    from .transaction_info_list import TransactionInfoList
    from .transaction_info_transaction_status import TransactionInfoTransactionStatus
_dynamic_imports: typing.Dict[str, str] = {
    "AcceptClaimResponseOptions": ".accept_claim_response_options",
    "AcceptClaimType": ".accept_claim_type",
    "AcceptClaimTypeList": ".accept_claim_type_list",
    "AcknowledgeReturnItemResponseOptions": ".acknowledge_return_item_response_options",
    "AcknowledgementType": ".acknowledgement_type",
    "AcknowledgementTypeList": ".acknowledgement_type_list",
    "ActionInfo": ".action_info",
    "ActionInfoAction": ".action_info_action",
    "AddressDetails": ".address_details",
    "AddressPortable": ".address_portable",
    "Adjudication": ".adjudication",
    "AdjudicationList": ".adjudication_list",
    "AdjudicationReason": ".adjudication_reason",
    "AdjudicationType": ".adjudication_type",
    "AgreedRefundDetails": ".agreed_refund_details",
    "AllowedResponseOptions": ".allowed_response_options",
    "BillingDisputesProperties": ".billing_disputes_properties",
    "Buyer": ".buyer",
    "BuyerEscalationReason": ".buyer_escalation_reason",
    "CanceledRecurringBilling": ".canceled_recurring_billing",
    "CancellationDetails": ".cancellation_details",
    "CancellationDetailsCancellationMode": ".cancellation_details_cancellation_mode",
    "CommunicationDetails": ".communication_details",
    "CountryCode": ".country_code",
    "CreditNotProcessed": ".credit_not_processed",
    "CreditNotProcessedIssueType": ".credit_not_processed_issue_type",
    "Cryptocurrency": ".cryptocurrency",
    "CryptocurrencyDecimals": ".cryptocurrency_decimals",
    "CryptocurrencyQuantity": ".cryptocurrency_quantity",
    "CryptocurrencySubunitsQuantity": ".cryptocurrency_subunits_quantity",
    "CryptocurrencySymbol": ".cryptocurrency_symbol",
    "CurrencyCode": ".currency_code",
    "DateTime": ".date_time",
    "DefinitionsDocumentList": ".definitions_document_list",
    "DefinitionsLinkDescriptionList": ".definitions_link_description_list",
    "DefinitionsSubReasons": ".definitions_sub_reasons",
    "DefinitionsSubReasonsList": ".definitions_sub_reasons_list",
    "Dispute": ".dispute",
    "DisputeChannel": ".dispute_channel",
    "DisputeInfo": ".dispute_info",
    "DisputeInfoList": ".dispute_info_list",
    "DisputeLifecycleStage": ".dispute_lifecycle_stage",
    "DisputeOutcome": ".dispute_outcome",
    "DisputeOutcomeOutcomeCode": ".dispute_outcome_outcome_code",
    "DisputeReason": ".dispute_reason",
    "DisputeSearch": ".dispute_search",
    "DisputeSource": ".dispute_source",
    "DisputeState": ".dispute_state",
    "Document": ".document",
    "DocumentList": ".document_list",
    "DuplicateTransaction": ".duplicate_transaction",
    "EmailAddress": ".email_address",
    "Error": ".error",
    "Error400": ".error400",
    "Error400Message": ".error400message",
    "Error401": ".error401",
    "Error401Message": ".error401message",
    "Error403": ".error403",
    "Error403Message": ".error403message",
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
    "ErrorDetails2": ".error_details2",
    "ErrorDetailsList": ".error_details_list",
    "ErrorLinkDescription": ".error_link_description",
    "ErrorLinkDescriptionMethod": ".error_link_description_method",
    "ErrorLocation": ".error_location",
    "EscalateResponse": ".escalate_response",
    "Evidence": ".evidence",
    "EvidenceEvidenceType": ".evidence_evidence_type",
    "EvidenceInfo": ".evidence_info",
    "EvidenceList": ".evidence_list",
    "EvidenceSource": ".evidence_source",
    "Extensions": ".extensions",
    "ExtensionsBillingDisputeProperties": ".extensions_billing_dispute_properties",
    "ExtensionsMerchandizeDisputeProperties": ".extensions_merchandize_dispute_properties",
    "ExtensionsMerchandizeDisputePropertiesIssueType": ".extensions_merchandize_dispute_properties_issue_type",
    "FeePolicy": ".fee_policy",
    "FundMovement": ".fund_movement",
    "FundMovementList": ".fund_movement_list",
    "FundMovementParty": ".fund_movement_party",
    "FundMovementReason": ".fund_movement_reason",
    "FundMovementType": ".fund_movement_type",
    "IncorrectTransactionAmount": ".incorrect_transaction_amount",
    "ItemAgreedRefundDetails": ".item_agreed_refund_details",
    "ItemBookingDetails": ".item_booking_details",
    "ItemCancellationDetails": ".item_cancellation_details",
    "ItemDigitalDownloadDetails": ".item_digital_download_details",
    "ItemInfo": ".item_info",
    "ItemInfoList": ".item_info_list",
    "ItemProductDetails": ".item_product_details",
    "ItemServiceDetails": ".item_service_details",
    "ItemType": ".item_type",
    "LinkDescription": ".link_description",
    "LinkDescriptionList": ".link_description_list",
    "LinkDescriptionMethod": ".link_description_method",
    "MakeOfferResponseOptions": ".make_offer_response_options",
    "MerchandizeDisputeProperties": ".merchandize_dispute_properties",
    "MerchandizeDisputePropertiesIssueType": ".merchandize_dispute_properties_issue_type",
    "MerchantContactedMode": ".merchant_contacted_mode",
    "MerchantContactedOutcome": ".merchant_contacted_outcome",
    "Message": ".message",
    "MessageList": ".message_list",
    "MessagePostedBy": ".message_posted_by",
    "Money": ".money",
    "MoneyMovement": ".money_movement",
    "MoneyMovementAffectedParty": ".money_movement_affected_party",
    "MoneyMovementList": ".money_movement_list",
    "MoneyMovementReason": ".money_movement_reason",
    "MoneyMovementType": ".money_movement_type",
    "OauthScope": ".oauth_scope",
    "Offer": ".offer",
    "OfferHistory": ".offer_history",
    "OfferHistoryActor": ".offer_history_actor",
    "OfferHistoryEventType": ".offer_history_event_type",
    "OfferHistoryList": ".offer_history_list",
    "OfferType": ".offer_type",
    "OfferTypeList": ".offer_type_list",
    "Patch": ".patch",
    "PatchOp": ".patch_op",
    "PatchRequest": ".patch_request",
    "PaymentByOtherMeans": ".payment_by_other_means",
    "PaymentByOtherMeansPaymentMethod": ".payment_by_other_means_payment_method",
    "PaymentProcessor": ".payment_processor",
    "ProductDetails": ".product_details",
    "ProductDetailsProductReceived": ".product_details_product_received",
    "RefundDetails": ".refund_details",
    "RefundIds": ".refund_ids",
    "RefundIdsList": ".refund_ids_list",
    "ReturnDetails": ".return_details",
    "ReturnDetailsMode": ".return_details_mode",
    "Seller": ".seller",
    "ServiceDetails": ".service_details",
    "ServiceDetailsServiceStarted": ".service_details_service_started",
    "Status": ".status",
    "SubReasons": ".sub_reasons",
    "SubReasonsList": ".sub_reasons_list",
    "SubsequentAction": ".subsequent_action",
    "SupportingInfo": ".supporting_info",
    "SupportingInfoDefinitionsDocumentList": ".supporting_info_definitions_document_list",
    "SupportingInfoList": ".supporting_info_list",
    "SupportingInfoSource": ".supporting_info_source",
    "TrackingInfo": ".tracking_info",
    "TrackingInfoCarrierName": ".tracking_info_carrier_name",
    "TrackingInfoList": ".tracking_info_list",
    "TransactionInfo": ".transaction_info",
    "TransactionInfoList": ".transaction_info_list",
    "TransactionInfoTransactionStatus": ".transaction_info_transaction_status",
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
    "AcceptClaimResponseOptions",
    "AcceptClaimType",
    "AcceptClaimTypeList",
    "AcknowledgeReturnItemResponseOptions",
    "AcknowledgementType",
    "AcknowledgementTypeList",
    "ActionInfo",
    "ActionInfoAction",
    "AddressDetails",
    "AddressPortable",
    "Adjudication",
    "AdjudicationList",
    "AdjudicationReason",
    "AdjudicationType",
    "AgreedRefundDetails",
    "AllowedResponseOptions",
    "BillingDisputesProperties",
    "Buyer",
    "BuyerEscalationReason",
    "CanceledRecurringBilling",
    "CancellationDetails",
    "CancellationDetailsCancellationMode",
    "CommunicationDetails",
    "CountryCode",
    "CreditNotProcessed",
    "CreditNotProcessedIssueType",
    "Cryptocurrency",
    "CryptocurrencyDecimals",
    "CryptocurrencyQuantity",
    "CryptocurrencySubunitsQuantity",
    "CryptocurrencySymbol",
    "CurrencyCode",
    "DateTime",
    "DefinitionsDocumentList",
    "DefinitionsLinkDescriptionList",
    "DefinitionsSubReasons",
    "DefinitionsSubReasonsList",
    "Dispute",
    "DisputeChannel",
    "DisputeInfo",
    "DisputeInfoList",
    "DisputeLifecycleStage",
    "DisputeOutcome",
    "DisputeOutcomeOutcomeCode",
    "DisputeReason",
    "DisputeSearch",
    "DisputeSource",
    "DisputeState",
    "Document",
    "DocumentList",
    "DuplicateTransaction",
    "EmailAddress",
    "Error",
    "Error400",
    "Error400Message",
    "Error401",
    "Error401Message",
    "Error403",
    "Error403Message",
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
    "ErrorDetails2",
    "ErrorDetailsList",
    "ErrorLinkDescription",
    "ErrorLinkDescriptionMethod",
    "ErrorLocation",
    "EscalateResponse",
    "Evidence",
    "EvidenceEvidenceType",
    "EvidenceInfo",
    "EvidenceList",
    "EvidenceSource",
    "Extensions",
    "ExtensionsBillingDisputeProperties",
    "ExtensionsMerchandizeDisputeProperties",
    "ExtensionsMerchandizeDisputePropertiesIssueType",
    "FeePolicy",
    "FundMovement",
    "FundMovementList",
    "FundMovementParty",
    "FundMovementReason",
    "FundMovementType",
    "IncorrectTransactionAmount",
    "ItemAgreedRefundDetails",
    "ItemBookingDetails",
    "ItemCancellationDetails",
    "ItemDigitalDownloadDetails",
    "ItemInfo",
    "ItemInfoList",
    "ItemProductDetails",
    "ItemServiceDetails",
    "ItemType",
    "LinkDescription",
    "LinkDescriptionList",
    "LinkDescriptionMethod",
    "MakeOfferResponseOptions",
    "MerchandizeDisputeProperties",
    "MerchandizeDisputePropertiesIssueType",
    "MerchantContactedMode",
    "MerchantContactedOutcome",
    "Message",
    "MessageList",
    "MessagePostedBy",
    "Money",
    "MoneyMovement",
    "MoneyMovementAffectedParty",
    "MoneyMovementList",
    "MoneyMovementReason",
    "MoneyMovementType",
    "OauthScope",
    "Offer",
    "OfferHistory",
    "OfferHistoryActor",
    "OfferHistoryEventType",
    "OfferHistoryList",
    "OfferType",
    "OfferTypeList",
    "Patch",
    "PatchOp",
    "PatchRequest",
    "PaymentByOtherMeans",
    "PaymentByOtherMeansPaymentMethod",
    "PaymentProcessor",
    "ProductDetails",
    "ProductDetailsProductReceived",
    "RefundDetails",
    "RefundIds",
    "RefundIdsList",
    "ReturnDetails",
    "ReturnDetailsMode",
    "Seller",
    "ServiceDetails",
    "ServiceDetailsServiceStarted",
    "Status",
    "SubReasons",
    "SubReasonsList",
    "SubsequentAction",
    "SupportingInfo",
    "SupportingInfoDefinitionsDocumentList",
    "SupportingInfoList",
    "SupportingInfoSource",
    "TrackingInfo",
    "TrackingInfoCarrierName",
    "TrackingInfoList",
    "TransactionInfo",
    "TransactionInfoList",
    "TransactionInfoTransactionStatus",
]
