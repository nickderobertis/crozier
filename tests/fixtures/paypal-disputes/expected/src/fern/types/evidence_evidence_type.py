

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvidenceEvidenceType(enum.StrEnum):
    """
    The evidence type.
    """

    PROOF_OF_FULFILLMENT = "PROOF_OF_FULFILLMENT"
    PROOF_OF_REFUND = "PROOF_OF_REFUND"
    PROOF_OF_DELIVERY_SIGNATURE = "PROOF_OF_DELIVERY_SIGNATURE"
    PROOF_OF_RECEIPT_COPY = "PROOF_OF_RECEIPT_COPY"
    RETURN_POLICY = "RETURN_POLICY"
    BILLING_AGREEMENT = "BILLING_AGREEMENT"
    PROOF_OF_RESHIPMENT = "PROOF_OF_RESHIPMENT"
    ITEM_DESCRIPTION = "ITEM_DESCRIPTION"
    POLICE_REPORT = "POLICE_REPORT"
    AFFIDAVIT = "AFFIDAVIT"
    PAID_WITH_OTHER_METHOD = "PAID_WITH_OTHER_METHOD"
    COPY_OF_CONTRACT = "COPY_OF_CONTRACT"
    TERMINAL_ATM_RECEIPT = "TERMINAL_ATM_RECEIPT"
    PRICE_DIFFERENCE_REASON = "PRICE_DIFFERENCE_REASON"
    SOURCE_CONVERSION_RATE = "SOURCE_CONVERSION_RATE"
    BANK_STATEMENT = "BANK_STATEMENT"
    CREDIT_DUE_REASON = "CREDIT_DUE_REASON"
    REQUEST_CREDIT_RECEIPT = "REQUEST_CREDIT_RECEIPT"
    PROOF_OF_RETURN = "PROOF_OF_RETURN"
    CREATE = "CREATE"
    CHANGE_REASON = "CHANGE_REASON"
    PROOF_OF_REFUND_OUTSIDE_PAYPAL = "PROOF_OF_REFUND_OUTSIDE_PAYPAL"
    RECEIPT_OF_MERCHANDISE = "RECEIPT_OF_MERCHANDISE"
    CUSTOMS_DOCUMENT = "CUSTOMS_DOCUMENT"
    CUSTOMS_FEE_RECEIPT = "CUSTOMS_FEE_RECEIPT"
    INFORMATION_ON_RESOLUTION = "INFORMATION_ON_RESOLUTION"
    ADDITIONAL_INFORMATION_OF_ITEM = "ADDITIONAL_INFORMATION_OF_ITEM"
    DETAILS_OF_PURCHASE = "DETAILS_OF_PURCHASE"
    PROOF_OF_SIGNIFICANT_DIFFERENCE = "PROOF_OF_SIGNIFICANT_DIFFERENCE"
    PROOF_OF_SOFTWARE_OR_SERVICE_NOT_AS_DESCRIBED = "PROOF_OF_SOFTWARE_OR_SERVICE_NOT_AS_DESCRIBED"
    PROOF_OF_CONFISCATION = "PROOF_OF_CONFISCATION"
    PROOF_OF_DAMAGE = "PROOF_OF_DAMAGE"
    COPY_OF_LAW_ENFORCEMENT_AGENCY_REPORT = "COPY_OF_LAW_ENFORCEMENT_AGENCY_REPORT"
    ADDITIONAL_PROOF_OF_SHIPMENT = "ADDITIONAL_PROOF_OF_SHIPMENT"
    PROOF_OF_DENIAL_BY_CARRIER = "PROOF_OF_DENIAL_BY_CARRIER"
    THIRDPARTY_PROOF_FOR_DAMAGE_OR_SIGNIFICANT_DIFFERENCE = "THIRDPARTY_PROOF_FOR_DAMAGE_OR_SIGNIFICANT_DIFFERENCE"
    VALID_SUPPORTING_DOCUMENT = "VALID_SUPPORTING_DOCUMENT"
    LEGIBLE_SUPPORTING_DOCUMENT = "LEGIBLE_SUPPORTING_DOCUMENT"
    RETURN_TRACKING_INFORMATION = "RETURN_TRACKING_INFORMATION"
    DELIVERY_RECEIPT = "DELIVERY_RECEIPT"
    PROOF_OF_INSTORE_RECEIPT = "PROOF_OF_INSTORE_RECEIPT"
    ADDITIONAL_TRACKING_INFORMATION = "ADDITIONAL_TRACKING_INFORMATION"
    PROOF_OF_SHIPMENT_POSTAGE = "PROOF_OF_SHIPMENT_POSTAGE"
    ONLINE_TRACKING_INFORMATION = "ONLINE_TRACKING_INFORMATION"
    PROOF_OF_INSTORE_REFUND = "PROOF_OF_INSTORE_REFUND"
    PROOF_FOR_SOFTWARE_OR_SERVICE_DELIVERED = "PROOF_FOR_SOFTWARE_OR_SERVICE_DELIVERED"
    RETURN_ADDRESS_FOR_SHIPPING = "RETURN_ADDRESS_FOR_SHIPPING"
    COPY_OF_THE_EPARCEL_MANIFEST = "COPY_OF_THE_EPARCEL_MANIFEST"
    COPY_OF_SHIPPING_MANIFEST = "COPY_OF_SHIPPING_MANIFEST"
    APPEAL_AFFIDAVIT = "APPEAL_AFFIDAVIT"
    RECEIPT_OF_REPLACEMENT = "RECEIPT_OF_REPLACEMENT"
    COPY_OF_DRIVERS_LICENSE = "COPY_OF_DRIVERS_LICENSE"
    ACCOUNT_CHANGE_INFORMATION = "ACCOUNT_CHANGE_INFORMATION"
    DELIVERY_ADDRESS = "DELIVERY_ADDRESS"
    CONFIRMATION_OF_RESOLUTION = "CONFIRMATION_OF_RESOLUTION"
    MERCHANT_RESPONSE = "MERCHANT_RESPONSE"
    PERMISSION_DESCRIPTION = "PERMISSION_DESCRIPTION"
    STATUS_OF_MERCHANDISE = "STATUS_OF_MERCHANDISE"
    LOST_CARD_DETAILS = "LOST_CARD_DETAILS"
    LAST_VALID_TRANSACTION_DETAILS = "LAST_VALID_TRANSACTION_DETAILS"
    ADDITIONAL_PROOF_OF_RETURN = "ADDITIONAL_PROOF_OF_RETURN"
    DECLARATION = "DECLARATION"
    PROOF_OF_MISSING_ITEMS = "PROOF_OF_MISSING_ITEMS"
    PROOF_OF_EMPTY_PACKAGE_OR_DIFFERENT_ITEM = "PROOF_OF_EMPTY_PACKAGE_OR_DIFFERENT_ITEM"
    PROOF_OF_ITEM_NOT_RECEIVED = "PROOF_OF_ITEM_NOT_RECEIVED"
    ORDER_DETAILS = "ORDER_DETAILS"
    LISTING_URL = "LISTING_URL"
    SHIPPING_INSURANCE = "SHIPPING_INSURANCE"
    BUYER_RESPONSE = "BUYER_RESPONSE"
    PHOTOS_OF_SHIPPED_ITEM = "PHOTOS_OF_SHIPPED_ITEM"
    OTHER = "OTHER"
    CANCELLATION_DETAILS = "CANCELLATION_DETAILS"
    MERCHANT_CONTACT_DETAILS = "MERCHANT_CONTACT_DETAILS"
    ITEM_DETAILS = "ITEM_DETAILS"
    CORRECT_RECIPIENT_INFORMATION = "CORRECT_RECIPIENT_INFORMATION"
    EXPLANATION_OF_FUNDS_NOT_DELIVERED = "EXPLANATION_OF_FUNDS_NOT_DELIVERED"

    def visit(
        self,
        proof_of_fulfillment: typing.Callable[[], T_Result],
        proof_of_refund: typing.Callable[[], T_Result],
        proof_of_delivery_signature: typing.Callable[[], T_Result],
        proof_of_receipt_copy: typing.Callable[[], T_Result],
        return_policy: typing.Callable[[], T_Result],
        billing_agreement: typing.Callable[[], T_Result],
        proof_of_reshipment: typing.Callable[[], T_Result],
        item_description: typing.Callable[[], T_Result],
        police_report: typing.Callable[[], T_Result],
        affidavit: typing.Callable[[], T_Result],
        paid_with_other_method: typing.Callable[[], T_Result],
        copy_of_contract: typing.Callable[[], T_Result],
        terminal_atm_receipt: typing.Callable[[], T_Result],
        price_difference_reason: typing.Callable[[], T_Result],
        source_conversion_rate: typing.Callable[[], T_Result],
        bank_statement: typing.Callable[[], T_Result],
        credit_due_reason: typing.Callable[[], T_Result],
        request_credit_receipt: typing.Callable[[], T_Result],
        proof_of_return: typing.Callable[[], T_Result],
        create: typing.Callable[[], T_Result],
        change_reason: typing.Callable[[], T_Result],
        proof_of_refund_outside_paypal: typing.Callable[[], T_Result],
        receipt_of_merchandise: typing.Callable[[], T_Result],
        customs_document: typing.Callable[[], T_Result],
        customs_fee_receipt: typing.Callable[[], T_Result],
        information_on_resolution: typing.Callable[[], T_Result],
        additional_information_of_item: typing.Callable[[], T_Result],
        details_of_purchase: typing.Callable[[], T_Result],
        proof_of_significant_difference: typing.Callable[[], T_Result],
        proof_of_software_or_service_not_as_described: typing.Callable[[], T_Result],
        proof_of_confiscation: typing.Callable[[], T_Result],
        proof_of_damage: typing.Callable[[], T_Result],
        copy_of_law_enforcement_agency_report: typing.Callable[[], T_Result],
        additional_proof_of_shipment: typing.Callable[[], T_Result],
        proof_of_denial_by_carrier: typing.Callable[[], T_Result],
        thirdparty_proof_for_damage_or_significant_difference: typing.Callable[[], T_Result],
        valid_supporting_document: typing.Callable[[], T_Result],
        legible_supporting_document: typing.Callable[[], T_Result],
        return_tracking_information: typing.Callable[[], T_Result],
        delivery_receipt: typing.Callable[[], T_Result],
        proof_of_instore_receipt: typing.Callable[[], T_Result],
        additional_tracking_information: typing.Callable[[], T_Result],
        proof_of_shipment_postage: typing.Callable[[], T_Result],
        online_tracking_information: typing.Callable[[], T_Result],
        proof_of_instore_refund: typing.Callable[[], T_Result],
        proof_for_software_or_service_delivered: typing.Callable[[], T_Result],
        return_address_for_shipping: typing.Callable[[], T_Result],
        copy_of_the_eparcel_manifest: typing.Callable[[], T_Result],
        copy_of_shipping_manifest: typing.Callable[[], T_Result],
        appeal_affidavit: typing.Callable[[], T_Result],
        receipt_of_replacement: typing.Callable[[], T_Result],
        copy_of_drivers_license: typing.Callable[[], T_Result],
        account_change_information: typing.Callable[[], T_Result],
        delivery_address: typing.Callable[[], T_Result],
        confirmation_of_resolution: typing.Callable[[], T_Result],
        merchant_response: typing.Callable[[], T_Result],
        permission_description: typing.Callable[[], T_Result],
        status_of_merchandise: typing.Callable[[], T_Result],
        lost_card_details: typing.Callable[[], T_Result],
        last_valid_transaction_details: typing.Callable[[], T_Result],
        additional_proof_of_return: typing.Callable[[], T_Result],
        declaration: typing.Callable[[], T_Result],
        proof_of_missing_items: typing.Callable[[], T_Result],
        proof_of_empty_package_or_different_item: typing.Callable[[], T_Result],
        proof_of_item_not_received: typing.Callable[[], T_Result],
        order_details: typing.Callable[[], T_Result],
        listing_url: typing.Callable[[], T_Result],
        shipping_insurance: typing.Callable[[], T_Result],
        buyer_response: typing.Callable[[], T_Result],
        photos_of_shipped_item: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
        cancellation_details: typing.Callable[[], T_Result],
        merchant_contact_details: typing.Callable[[], T_Result],
        item_details: typing.Callable[[], T_Result],
        correct_recipient_information: typing.Callable[[], T_Result],
        explanation_of_funds_not_delivered: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EvidenceEvidenceType.PROOF_OF_FULFILLMENT:
            return proof_of_fulfillment()
        if self is EvidenceEvidenceType.PROOF_OF_REFUND:
            return proof_of_refund()
        if self is EvidenceEvidenceType.PROOF_OF_DELIVERY_SIGNATURE:
            return proof_of_delivery_signature()
        if self is EvidenceEvidenceType.PROOF_OF_RECEIPT_COPY:
            return proof_of_receipt_copy()
        if self is EvidenceEvidenceType.RETURN_POLICY:
            return return_policy()
        if self is EvidenceEvidenceType.BILLING_AGREEMENT:
            return billing_agreement()
        if self is EvidenceEvidenceType.PROOF_OF_RESHIPMENT:
            return proof_of_reshipment()
        if self is EvidenceEvidenceType.ITEM_DESCRIPTION:
            return item_description()
        if self is EvidenceEvidenceType.POLICE_REPORT:
            return police_report()
        if self is EvidenceEvidenceType.AFFIDAVIT:
            return affidavit()
        if self is EvidenceEvidenceType.PAID_WITH_OTHER_METHOD:
            return paid_with_other_method()
        if self is EvidenceEvidenceType.COPY_OF_CONTRACT:
            return copy_of_contract()
        if self is EvidenceEvidenceType.TERMINAL_ATM_RECEIPT:
            return terminal_atm_receipt()
        if self is EvidenceEvidenceType.PRICE_DIFFERENCE_REASON:
            return price_difference_reason()
        if self is EvidenceEvidenceType.SOURCE_CONVERSION_RATE:
            return source_conversion_rate()
        if self is EvidenceEvidenceType.BANK_STATEMENT:
            return bank_statement()
        if self is EvidenceEvidenceType.CREDIT_DUE_REASON:
            return credit_due_reason()
        if self is EvidenceEvidenceType.REQUEST_CREDIT_RECEIPT:
            return request_credit_receipt()
        if self is EvidenceEvidenceType.PROOF_OF_RETURN:
            return proof_of_return()
        if self is EvidenceEvidenceType.CREATE:
            return create()
        if self is EvidenceEvidenceType.CHANGE_REASON:
            return change_reason()
        if self is EvidenceEvidenceType.PROOF_OF_REFUND_OUTSIDE_PAYPAL:
            return proof_of_refund_outside_paypal()
        if self is EvidenceEvidenceType.RECEIPT_OF_MERCHANDISE:
            return receipt_of_merchandise()
        if self is EvidenceEvidenceType.CUSTOMS_DOCUMENT:
            return customs_document()
        if self is EvidenceEvidenceType.CUSTOMS_FEE_RECEIPT:
            return customs_fee_receipt()
        if self is EvidenceEvidenceType.INFORMATION_ON_RESOLUTION:
            return information_on_resolution()
        if self is EvidenceEvidenceType.ADDITIONAL_INFORMATION_OF_ITEM:
            return additional_information_of_item()
        if self is EvidenceEvidenceType.DETAILS_OF_PURCHASE:
            return details_of_purchase()
        if self is EvidenceEvidenceType.PROOF_OF_SIGNIFICANT_DIFFERENCE:
            return proof_of_significant_difference()
        if self is EvidenceEvidenceType.PROOF_OF_SOFTWARE_OR_SERVICE_NOT_AS_DESCRIBED:
            return proof_of_software_or_service_not_as_described()
        if self is EvidenceEvidenceType.PROOF_OF_CONFISCATION:
            return proof_of_confiscation()
        if self is EvidenceEvidenceType.PROOF_OF_DAMAGE:
            return proof_of_damage()
        if self is EvidenceEvidenceType.COPY_OF_LAW_ENFORCEMENT_AGENCY_REPORT:
            return copy_of_law_enforcement_agency_report()
        if self is EvidenceEvidenceType.ADDITIONAL_PROOF_OF_SHIPMENT:
            return additional_proof_of_shipment()
        if self is EvidenceEvidenceType.PROOF_OF_DENIAL_BY_CARRIER:
            return proof_of_denial_by_carrier()
        if self is EvidenceEvidenceType.THIRDPARTY_PROOF_FOR_DAMAGE_OR_SIGNIFICANT_DIFFERENCE:
            return thirdparty_proof_for_damage_or_significant_difference()
        if self is EvidenceEvidenceType.VALID_SUPPORTING_DOCUMENT:
            return valid_supporting_document()
        if self is EvidenceEvidenceType.LEGIBLE_SUPPORTING_DOCUMENT:
            return legible_supporting_document()
        if self is EvidenceEvidenceType.RETURN_TRACKING_INFORMATION:
            return return_tracking_information()
        if self is EvidenceEvidenceType.DELIVERY_RECEIPT:
            return delivery_receipt()
        if self is EvidenceEvidenceType.PROOF_OF_INSTORE_RECEIPT:
            return proof_of_instore_receipt()
        if self is EvidenceEvidenceType.ADDITIONAL_TRACKING_INFORMATION:
            return additional_tracking_information()
        if self is EvidenceEvidenceType.PROOF_OF_SHIPMENT_POSTAGE:
            return proof_of_shipment_postage()
        if self is EvidenceEvidenceType.ONLINE_TRACKING_INFORMATION:
            return online_tracking_information()
        if self is EvidenceEvidenceType.PROOF_OF_INSTORE_REFUND:
            return proof_of_instore_refund()
        if self is EvidenceEvidenceType.PROOF_FOR_SOFTWARE_OR_SERVICE_DELIVERED:
            return proof_for_software_or_service_delivered()
        if self is EvidenceEvidenceType.RETURN_ADDRESS_FOR_SHIPPING:
            return return_address_for_shipping()
        if self is EvidenceEvidenceType.COPY_OF_THE_EPARCEL_MANIFEST:
            return copy_of_the_eparcel_manifest()
        if self is EvidenceEvidenceType.COPY_OF_SHIPPING_MANIFEST:
            return copy_of_shipping_manifest()
        if self is EvidenceEvidenceType.APPEAL_AFFIDAVIT:
            return appeal_affidavit()
        if self is EvidenceEvidenceType.RECEIPT_OF_REPLACEMENT:
            return receipt_of_replacement()
        if self is EvidenceEvidenceType.COPY_OF_DRIVERS_LICENSE:
            return copy_of_drivers_license()
        if self is EvidenceEvidenceType.ACCOUNT_CHANGE_INFORMATION:
            return account_change_information()
        if self is EvidenceEvidenceType.DELIVERY_ADDRESS:
            return delivery_address()
        if self is EvidenceEvidenceType.CONFIRMATION_OF_RESOLUTION:
            return confirmation_of_resolution()
        if self is EvidenceEvidenceType.MERCHANT_RESPONSE:
            return merchant_response()
        if self is EvidenceEvidenceType.PERMISSION_DESCRIPTION:
            return permission_description()
        if self is EvidenceEvidenceType.STATUS_OF_MERCHANDISE:
            return status_of_merchandise()
        if self is EvidenceEvidenceType.LOST_CARD_DETAILS:
            return lost_card_details()
        if self is EvidenceEvidenceType.LAST_VALID_TRANSACTION_DETAILS:
            return last_valid_transaction_details()
        if self is EvidenceEvidenceType.ADDITIONAL_PROOF_OF_RETURN:
            return additional_proof_of_return()
        if self is EvidenceEvidenceType.DECLARATION:
            return declaration()
        if self is EvidenceEvidenceType.PROOF_OF_MISSING_ITEMS:
            return proof_of_missing_items()
        if self is EvidenceEvidenceType.PROOF_OF_EMPTY_PACKAGE_OR_DIFFERENT_ITEM:
            return proof_of_empty_package_or_different_item()
        if self is EvidenceEvidenceType.PROOF_OF_ITEM_NOT_RECEIVED:
            return proof_of_item_not_received()
        if self is EvidenceEvidenceType.ORDER_DETAILS:
            return order_details()
        if self is EvidenceEvidenceType.LISTING_URL:
            return listing_url()
        if self is EvidenceEvidenceType.SHIPPING_INSURANCE:
            return shipping_insurance()
        if self is EvidenceEvidenceType.BUYER_RESPONSE:
            return buyer_response()
        if self is EvidenceEvidenceType.PHOTOS_OF_SHIPPED_ITEM:
            return photos_of_shipped_item()
        if self is EvidenceEvidenceType.OTHER:
            return other()
        if self is EvidenceEvidenceType.CANCELLATION_DETAILS:
            return cancellation_details()
        if self is EvidenceEvidenceType.MERCHANT_CONTACT_DETAILS:
            return merchant_contact_details()
        if self is EvidenceEvidenceType.ITEM_DETAILS:
            return item_details()
        if self is EvidenceEvidenceType.CORRECT_RECIPIENT_INFORMATION:
            return correct_recipient_information()
        if self is EvidenceEvidenceType.EXPLANATION_OF_FUNDS_NOT_DELIVERED:
            return explanation_of_funds_not_delivered()
