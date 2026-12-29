

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdjudicationReason(enum.StrEnum):
    """
    The reason for the adjudication type.
    """

    AMOUNT_DIFFERENCE_EXPECTED_DUE_TO_FEES = "AMOUNT_DIFFERENCE_EXPECTED_DUE_TO_FEES"
    BILLING_AGREEMENT_CHANGE_DISCLOSED = "BILLING_AGREEMENT_CHANGE_DISCLOSED"
    BILLING_AGREEMENT_CHANGE_NOT_DISCLOSED = "BILLING_AGREEMENT_CHANGE_NOT_DISCLOSED"
    BILLING_AGREEMENT_DATE_CHANGE_DISCLOSED = "BILLING_AGREEMENT_DATE_CHANGE_DISCLOSED"
    BILLING_AGREEMENT_DATE_CHANGE_NOT_DISCLOSED = "BILLING_AGREEMENT_DATE_CHANGE_NOT_DISCLOSED"
    BUYER_ATTEMPTED_RETURN = "BUYER_ATTEMPTED_RETURN"
    BUYER_BILLED_ONLY_ONCE = "BUYER_BILLED_ONLY_ONCE"
    BUYER_CANCELLED_CASE = "BUYER_CANCELLED_CASE"
    BUYER_CANCELLED_SERVICE = "BUYER_CANCELLED_SERVICE"
    BUYER_FAILED_TO_DESCRIBE_ISSUE = "BUYER_FAILED_TO_DESCRIBE_ISSUE"
    BUYER_HAS_POSSESSION_OF_THE_MERCHANDISE_OR_SERVICE = "BUYER_HAS_POSSESSION_OF_THE_MERCHANDISE_OR_SERVICE"
    BUYER_MADE_NO_ATTEMPT_TO_RESOLVE_WITH_SELLER = "BUYER_MADE_NO_ATTEMPT_TO_RESOLVE_WITH_SELLER"
    BUYER_NOT_IN_POSSESSION_OF_ITEM_TO_RETURN = "BUYER_NOT_IN_POSSESSION_OF_ITEM_TO_RETURN"
    BUYER_PROVIDED_CREDIT_RECEIPT = "BUYER_PROVIDED_CREDIT_RECEIPT"
    BUYER_RECEIVED_DUPLICATE_REFUND = "BUYER_RECEIVED_DUPLICATE_REFUND"
    CANCELLED_PER_TERMS_OF_BILLING_AGREEMENT = "CANCELLED_PER_TERMS_OF_BILLING_AGREEMENT"
    CARD_NOT_STOLEN = "CARD_NOT_STOLEN"
    CARD_NOT_STOLEN_BEFORE_AUTH = "CARD_NOT_STOLEN_BEFORE_AUTH"
    CUSTOMER_RECOGNIZES_TRANSACTION = "CUSTOMER_RECOGNIZES_TRANSACTION"
    DECISION_BASED_ON_AVAILABLE_INFORMATION = "DECISION_BASED_ON_AVAILABLE_INFORMATION"
    DELIVERY_AFTER_EXPECTED_DELIVERY_DATE = "DELIVERY_AFTER_EXPECTED_DELIVERY_DATE"
    DELIVERY_DUE_WITHIN_EXPECTED_DELIVERY_DATE = "DELIVERY_DUE_WITHIN_EXPECTED_DELIVERY_DATE"
    DELIVERY_OR_SERVICE_REFUSED = "DELIVERY_OR_SERVICE_REFUSED"
    DOCUMENTATION_MATCHES_AMOUNT_CHARGED = "DOCUMENTATION_MATCHES_AMOUNT_CHARGED"
    DOCUMENTATION_MATCHES_AMOUNT_IN_PAYPAL_ACCOUNT = "DOCUMENTATION_MATCHES_AMOUNT_IN_PAYPAL_ACCOUNT"
    DUPLICATE_ADD_FUNDS = "DUPLICATE_ADD_FUNDS"
    EFFORTLESS_SELLER_PROTECTION = "EFFORTLESS_SELLER_PROTECTION"
    IN_PERSON_DELIVERY = "IN_PERSON_DELIVERY"
    INELIGIBLE_BUYER_PROTECTION_POLICY = "INELIGIBLE_BUYER_PROTECTION_POLICY"
    INELIGIBLE_SELLER_PROTECTION_POLICY = "INELIGIBLE_SELLER_PROTECTION_POLICY"
    INQUIRY_OFFER_ITEM_REPLACED = "INQUIRY_OFFER_ITEM_REPLACED"
    INQUIRY_OFFER_PARTIAL_REFUND = "INQUIRY_OFFER_PARTIAL_REFUND"
    INQUIRY_OFFER_REFUND_WITH_ITEM_RETURN = "INQUIRY_OFFER_REFUND_WITH_ITEM_RETURN"
    INQUIRY_OFFER_REFUND_WITH_REPLACEMENT = "INQUIRY_OFFER_REFUND_WITH_REPLACEMENT"
    INVALID_APPEAL_REASON = "INVALID_APPEAL_REASON"
    INVALID_CHARGEBACK_SELLER_FAVOUR = "INVALID_CHARGEBACK_SELLER_FAVOUR"
    INVALID_DELIVERY_PROOF = "INVALID_DELIVERY_PROOF"
    INVALID_DELIVERY_PROOF_SIGNATURE = "INVALID_DELIVERY_PROOF_SIGNATURE"
    INVALID_DOCUMENTATION = "INVALID_DOCUMENTATION"
    INVALID_PROOF_OF_SHIPMENT = "INVALID_PROOF_OF_SHIPMENT"
    INVALID_REFUND_PROOF = "INVALID_REFUND_PROOF"
    INVALID_RETURN_DELIVERY_NO_SIGNATURE_PROOF = "INVALID_RETURN_DELIVERY_NO_SIGNATURE_PROOF"
    INVALID_RETURN_DELIVERY_PROOF = "INVALID_RETURN_DELIVERY_PROOF"
    INVALID_TRACKING = "INVALID_TRACKING"
    ITEM_ALTERED_REPAIRED = "ITEM_ALTERED_REPAIRED"
    ITEM_NOT_AS_ADVERTISED = "ITEM_NOT_AS_ADVERTISED"
    ITEM_NOT_AS_DESCRIBED = "ITEM_NOT_AS_DESCRIBED"
    ITEM_NOT_DAMAGED = "ITEM_NOT_DAMAGED"
    ITEM_NOT_DELIVERED = "ITEM_NOT_DELIVERED"
    ITEM_NOT_RETURNED_TO_SELLER = "ITEM_NOT_RETURNED_TO_SELLER"
    ITEM_NOT_SHIPPED = "ITEM_NOT_SHIPPED"
    ITEM_OF_DIFFERENT_QUALITY_OR_QUANTITY = "ITEM_OF_DIFFERENT_QUALITY_OR_QUANTITY"
    ITEM_OUT_OF_STOCK_AND_NOT_DELIVERED = "ITEM_OUT_OF_STOCK_AND_NOT_DELIVERED"
    ITEM_RETURNED_TO_SELLER = "ITEM_RETURNED_TO_SELLER"
    ITEM_SERVICE_MISREPRESENTED = "ITEM_SERVICE_MISREPRESENTED"
    ITEM_SERVICE_NOT_MISREPRESENTED = "ITEM_SERVICE_NOT_MISREPRESENTED"
    ITEM_SERVICE_RECEIVED_BY_BUYER = "ITEM_SERVICE_RECEIVED_BY_BUYER"
    ITEM_SOLD_AS_DESCRIBED = "ITEM_SOLD_AS_DESCRIBED"
    ITEM_VALUE_UNAFFECTED = "ITEM_VALUE_UNAFFECTED"
    MULTIPLE_APPEALS_WITH_SAME_REASON = "MULTIPLE_APPEALS_WITH_SAME_REASON"
    NO_DOCUMENTATION_FROM_BUYER = "NO_DOCUMENTATION_FROM_BUYER"
    NO_DOCUMENTATION_SUPPORTING_DUE_OF_CREDIT = "NO_DOCUMENTATION_SUPPORTING_DUE_OF_CREDIT"
    NO_PROOF_OF_DELIVERY = "NO_PROOF_OF_DELIVERY"
    NO_PROOF_OF_DELIVERY_INTANGIBLE = "NO_PROOF_OF_DELIVERY_INTANGIBLE"
    NO_PROTECTION_FOR_DIGITAL_GOODS_SERVICE = "NO_PROTECTION_FOR_DIGITAL_GOODS_SERVICE"
    NO_RESPONSE_FROM_BUYER = "NO_RESPONSE_FROM_BUYER"
    NO_RESPONSE_FROM_BUYER_FOR_ADDITIONAL_INFO_REQUEST = "NO_RESPONSE_FROM_BUYER_FOR_ADDITIONAL_INFO_REQUEST"
    NO_SELLER_RESPONSE = "NO_SELLER_RESPONSE"
    NO_SELLER_RESPONSE_FOR_ADDITIONAL_INFO_REQUEST = "NO_SELLER_RESPONSE_FOR_ADDITIONAL_INFO_REQUEST"
    NO_VALID_SHIPMENT_PROOF = "NO_VALID_SHIPMENT_PROOF"
    NOT_A_BILLING_ERROR = "NOT_A_BILLING_ERROR"
    NOT_AN_UNAUTHORIZED_TRANSACTION = "NOT_AN_UNAUTHORIZED_TRANSACTION"
    NOT_DUPLICATE_FUNDS_ADDED_ONCE = "NOT_DUPLICATE_FUNDS_ADDED_ONCE"
    NOT_DUPLICATE_FUNDS_WITHDRAWN_ONCE = "NOT_DUPLICATE_FUNDS_WITHDRAWN_ONCE"
    NOT_SHIPPED_TO_CORRECT_ADDRESS = "NOT_SHIPPED_TO_CORRECT_ADDRESS"
    PARTIAL_REFUND_ISSUED_FOR_MISSING_ITEMS = "PARTIAL_REFUND_ISSUED_FOR_MISSING_ITEMS"
    PARTIAL_REFUND_OFFER_ACCEPTED = "PARTIAL_REFUND_OFFER_ACCEPTED"
    PAYMENT_REVERSED_ALREADY = "PAYMENT_REVERSED_ALREADY"
    POS_SUBMITTED_INSTEAD_OF_POD = "POS_SUBMITTED_INSTEAD_OF_POD"
    PREAUTH_INSTALLMENT_DUE = "PREAUTH_INSTALLMENT_DUE"
    PROOF_OF_BILLING_AFTER_CANCELLATION_ACCEPTED = "PROOF_OF_BILLING_AFTER_CANCELLATION_ACCEPTED"
    PROOF_OF_DUPLICATE_DENIED_OR_INSUFFICIENT = "PROOF_OF_DUPLICATE_DENIED_OR_INSUFFICIENT"
    PROOF_OF_INCORRECT_TRANSACTION_AMOUNT_ACCEPTED = "PROOF_OF_INCORRECT_TRANSACTION_AMOUNT_ACCEPTED"
    PROOF_OF_PAID_BY_OTHER_MEANS_NOT_SUBMITTED = "PROOF_OF_PAID_BY_OTHER_MEANS_NOT_SUBMITTED"
    PROOF_OF_TRACKING_NOT_SUBMITTED = "PROOF_OF_TRACKING_NOT_SUBMITTED"
    PROTECTED_BY_PAYPAL = "PROTECTED_BY_PAYPAL"
    REPRESENTED_BY_PAYPAL = "REPRESENTED_BY_PAYPAL"
    SELLER_ACCEPTED_MULTIPLE_PAYMENTS = "SELLER_ACCEPTED_MULTIPLE_PAYMENTS"
    SELLER_AGREED_REFUND_WITHOUT_RETURN = "SELLER_AGREED_REFUND_WITHOUT_RETURN"
    SELLER_AGREED_TO_ISSUE_CREDIT = "SELLER_AGREED_TO_ISSUE_CREDIT"
    SELLER_ISSUED_CREDIT_TO_BUYER = "SELLER_ISSUED_CREDIT_TO_BUYER"
    SELLER_ISSUED_REFUND = "SELLER_ISSUED_REFUND"
    SELLER_NOT_REACHABLE = "SELLER_NOT_REACHABLE"
    SELLER_RECEIVED_PAYMENT_TWICE_OR_FOR_REPLACEMENT = "SELLER_RECEIVED_PAYMENT_TWICE_OR_FOR_REPLACEMENT"
    SELLER_REFUSED_REFUND = "SELLER_REFUSED_REFUND"
    SELLER_REFUSED_RETURN = "SELLER_REFUSED_RETURN"
    SELLER_SURCHARGED_BUYER = "SELLER_SURCHARGED_BUYER"
    SERVICE_NOT_COMPLETED_AS_AGREED = "SERVICE_NOT_COMPLETED_AS_AGREED"
    SHIPPING_COMPANY_WONT_SHIP = "SHIPPING_COMPANY_WONT_SHIP"
    TRACKING_PROOF_NOT_ENOUGH = "TRACKING_PROOF_NOT_ENOUGH"
    TRANSACTION_AUTHORIZED_BY_CARDHOLDER = "TRANSACTION_AUTHORIZED_BY_CARDHOLDER"
    TRANSACTION_CANCELLED_AFTER_AUTHORIZATION_DATE = "TRANSACTION_CANCELLED_AFTER_AUTHORIZATION_DATE"
    TRANSACTION_CANCELLED_BEFORE_SHIPMENT_SERVICE_DATE = "TRANSACTION_CANCELLED_BEFORE_SHIPMENT_SERVICE_DATE"
    TRANSACTION_MATCHES_BUYER_SPENDING_PATTERN = "TRANSACTION_MATCHES_BUYER_SPENDING_PATTERN"
    TRANSACTION_PROCESSED_CORRECTLY = "TRANSACTION_PROCESSED_CORRECTLY"
    TRUSTED_BUYER_PAYOUT = "TRUSTED_BUYER_PAYOUT"
    UNUSED_SHIPPING_LABEL = "UNUSED_SHIPPING_LABEL"
    VALID_PROOF_OF_DELIVERY = "VALID_PROOF_OF_DELIVERY"
    VALID_PROOF_OF_DELIVERY_WITH_SIGNATURE = "VALID_PROOF_OF_DELIVERY_WITH_SIGNATURE"
    VALID_PROOF_OF_REFUND = "VALID_PROOF_OF_REFUND"
    VALID_PROOF_SUPPORTING_CLAIM = "VALID_PROOF_SUPPORTING_CLAIM"
    VALID_RETURN_DELIVERY_PROOF = "VALID_RETURN_DELIVERY_PROOF"
    VALID_RETURN_DELIVERY_PROOF_WITH_SIGNATURE = "VALID_RETURN_DELIVERY_PROOF_WITH_SIGNATURE"
    VALID_SHIPMENT_PROOF = "VALID_SHIPMENT_PROOF"
    VALUE_AFFECTED_SIGNIFICANTLY = "VALUE_AFFECTED_SIGNIFICANTLY"
    PROTECTION_POLICY_APPLIES = "PROTECTION_POLICY_APPLIES"
    SNAD_DELAYED_FILING = "SNAD_DELAYED_FILING"
    FUNDS_TRANSFERRED_TO_INCORRECT_RECIPIENT = "FUNDS_TRANSFERRED_TO_INCORRECT_RECIPIENT"

    def visit(
        self,
        amount_difference_expected_due_to_fees: typing.Callable[[], T_Result],
        billing_agreement_change_disclosed: typing.Callable[[], T_Result],
        billing_agreement_change_not_disclosed: typing.Callable[[], T_Result],
        billing_agreement_date_change_disclosed: typing.Callable[[], T_Result],
        billing_agreement_date_change_not_disclosed: typing.Callable[[], T_Result],
        buyer_attempted_return: typing.Callable[[], T_Result],
        buyer_billed_only_once: typing.Callable[[], T_Result],
        buyer_cancelled_case: typing.Callable[[], T_Result],
        buyer_cancelled_service: typing.Callable[[], T_Result],
        buyer_failed_to_describe_issue: typing.Callable[[], T_Result],
        buyer_has_possession_of_the_merchandise_or_service: typing.Callable[[], T_Result],
        buyer_made_no_attempt_to_resolve_with_seller: typing.Callable[[], T_Result],
        buyer_not_in_possession_of_item_to_return: typing.Callable[[], T_Result],
        buyer_provided_credit_receipt: typing.Callable[[], T_Result],
        buyer_received_duplicate_refund: typing.Callable[[], T_Result],
        cancelled_per_terms_of_billing_agreement: typing.Callable[[], T_Result],
        card_not_stolen: typing.Callable[[], T_Result],
        card_not_stolen_before_auth: typing.Callable[[], T_Result],
        customer_recognizes_transaction: typing.Callable[[], T_Result],
        decision_based_on_available_information: typing.Callable[[], T_Result],
        delivery_after_expected_delivery_date: typing.Callable[[], T_Result],
        delivery_due_within_expected_delivery_date: typing.Callable[[], T_Result],
        delivery_or_service_refused: typing.Callable[[], T_Result],
        documentation_matches_amount_charged: typing.Callable[[], T_Result],
        documentation_matches_amount_in_paypal_account: typing.Callable[[], T_Result],
        duplicate_add_funds: typing.Callable[[], T_Result],
        effortless_seller_protection: typing.Callable[[], T_Result],
        in_person_delivery: typing.Callable[[], T_Result],
        ineligible_buyer_protection_policy: typing.Callable[[], T_Result],
        ineligible_seller_protection_policy: typing.Callable[[], T_Result],
        inquiry_offer_item_replaced: typing.Callable[[], T_Result],
        inquiry_offer_partial_refund: typing.Callable[[], T_Result],
        inquiry_offer_refund_with_item_return: typing.Callable[[], T_Result],
        inquiry_offer_refund_with_replacement: typing.Callable[[], T_Result],
        invalid_appeal_reason: typing.Callable[[], T_Result],
        invalid_chargeback_seller_favour: typing.Callable[[], T_Result],
        invalid_delivery_proof: typing.Callable[[], T_Result],
        invalid_delivery_proof_signature: typing.Callable[[], T_Result],
        invalid_documentation: typing.Callable[[], T_Result],
        invalid_proof_of_shipment: typing.Callable[[], T_Result],
        invalid_refund_proof: typing.Callable[[], T_Result],
        invalid_return_delivery_no_signature_proof: typing.Callable[[], T_Result],
        invalid_return_delivery_proof: typing.Callable[[], T_Result],
        invalid_tracking: typing.Callable[[], T_Result],
        item_altered_repaired: typing.Callable[[], T_Result],
        item_not_as_advertised: typing.Callable[[], T_Result],
        item_not_as_described: typing.Callable[[], T_Result],
        item_not_damaged: typing.Callable[[], T_Result],
        item_not_delivered: typing.Callable[[], T_Result],
        item_not_returned_to_seller: typing.Callable[[], T_Result],
        item_not_shipped: typing.Callable[[], T_Result],
        item_of_different_quality_or_quantity: typing.Callable[[], T_Result],
        item_out_of_stock_and_not_delivered: typing.Callable[[], T_Result],
        item_returned_to_seller: typing.Callable[[], T_Result],
        item_service_misrepresented: typing.Callable[[], T_Result],
        item_service_not_misrepresented: typing.Callable[[], T_Result],
        item_service_received_by_buyer: typing.Callable[[], T_Result],
        item_sold_as_described: typing.Callable[[], T_Result],
        item_value_unaffected: typing.Callable[[], T_Result],
        multiple_appeals_with_same_reason: typing.Callable[[], T_Result],
        no_documentation_from_buyer: typing.Callable[[], T_Result],
        no_documentation_supporting_due_of_credit: typing.Callable[[], T_Result],
        no_proof_of_delivery: typing.Callable[[], T_Result],
        no_proof_of_delivery_intangible: typing.Callable[[], T_Result],
        no_protection_for_digital_goods_service: typing.Callable[[], T_Result],
        no_response_from_buyer: typing.Callable[[], T_Result],
        no_response_from_buyer_for_additional_info_request: typing.Callable[[], T_Result],
        no_seller_response: typing.Callable[[], T_Result],
        no_seller_response_for_additional_info_request: typing.Callable[[], T_Result],
        no_valid_shipment_proof: typing.Callable[[], T_Result],
        not_a_billing_error: typing.Callable[[], T_Result],
        not_an_unauthorized_transaction: typing.Callable[[], T_Result],
        not_duplicate_funds_added_once: typing.Callable[[], T_Result],
        not_duplicate_funds_withdrawn_once: typing.Callable[[], T_Result],
        not_shipped_to_correct_address: typing.Callable[[], T_Result],
        partial_refund_issued_for_missing_items: typing.Callable[[], T_Result],
        partial_refund_offer_accepted: typing.Callable[[], T_Result],
        payment_reversed_already: typing.Callable[[], T_Result],
        pos_submitted_instead_of_pod: typing.Callable[[], T_Result],
        preauth_installment_due: typing.Callable[[], T_Result],
        proof_of_billing_after_cancellation_accepted: typing.Callable[[], T_Result],
        proof_of_duplicate_denied_or_insufficient: typing.Callable[[], T_Result],
        proof_of_incorrect_transaction_amount_accepted: typing.Callable[[], T_Result],
        proof_of_paid_by_other_means_not_submitted: typing.Callable[[], T_Result],
        proof_of_tracking_not_submitted: typing.Callable[[], T_Result],
        protected_by_paypal: typing.Callable[[], T_Result],
        represented_by_paypal: typing.Callable[[], T_Result],
        seller_accepted_multiple_payments: typing.Callable[[], T_Result],
        seller_agreed_refund_without_return: typing.Callable[[], T_Result],
        seller_agreed_to_issue_credit: typing.Callable[[], T_Result],
        seller_issued_credit_to_buyer: typing.Callable[[], T_Result],
        seller_issued_refund: typing.Callable[[], T_Result],
        seller_not_reachable: typing.Callable[[], T_Result],
        seller_received_payment_twice_or_for_replacement: typing.Callable[[], T_Result],
        seller_refused_refund: typing.Callable[[], T_Result],
        seller_refused_return: typing.Callable[[], T_Result],
        seller_surcharged_buyer: typing.Callable[[], T_Result],
        service_not_completed_as_agreed: typing.Callable[[], T_Result],
        shipping_company_wont_ship: typing.Callable[[], T_Result],
        tracking_proof_not_enough: typing.Callable[[], T_Result],
        transaction_authorized_by_cardholder: typing.Callable[[], T_Result],
        transaction_cancelled_after_authorization_date: typing.Callable[[], T_Result],
        transaction_cancelled_before_shipment_service_date: typing.Callable[[], T_Result],
        transaction_matches_buyer_spending_pattern: typing.Callable[[], T_Result],
        transaction_processed_correctly: typing.Callable[[], T_Result],
        trusted_buyer_payout: typing.Callable[[], T_Result],
        unused_shipping_label: typing.Callable[[], T_Result],
        valid_proof_of_delivery: typing.Callable[[], T_Result],
        valid_proof_of_delivery_with_signature: typing.Callable[[], T_Result],
        valid_proof_of_refund: typing.Callable[[], T_Result],
        valid_proof_supporting_claim: typing.Callable[[], T_Result],
        valid_return_delivery_proof: typing.Callable[[], T_Result],
        valid_return_delivery_proof_with_signature: typing.Callable[[], T_Result],
        valid_shipment_proof: typing.Callable[[], T_Result],
        value_affected_significantly: typing.Callable[[], T_Result],
        protection_policy_applies: typing.Callable[[], T_Result],
        snad_delayed_filing: typing.Callable[[], T_Result],
        funds_transferred_to_incorrect_recipient: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AdjudicationReason.AMOUNT_DIFFERENCE_EXPECTED_DUE_TO_FEES:
            return amount_difference_expected_due_to_fees()
        if self is AdjudicationReason.BILLING_AGREEMENT_CHANGE_DISCLOSED:
            return billing_agreement_change_disclosed()
        if self is AdjudicationReason.BILLING_AGREEMENT_CHANGE_NOT_DISCLOSED:
            return billing_agreement_change_not_disclosed()
        if self is AdjudicationReason.BILLING_AGREEMENT_DATE_CHANGE_DISCLOSED:
            return billing_agreement_date_change_disclosed()
        if self is AdjudicationReason.BILLING_AGREEMENT_DATE_CHANGE_NOT_DISCLOSED:
            return billing_agreement_date_change_not_disclosed()
        if self is AdjudicationReason.BUYER_ATTEMPTED_RETURN:
            return buyer_attempted_return()
        if self is AdjudicationReason.BUYER_BILLED_ONLY_ONCE:
            return buyer_billed_only_once()
        if self is AdjudicationReason.BUYER_CANCELLED_CASE:
            return buyer_cancelled_case()
        if self is AdjudicationReason.BUYER_CANCELLED_SERVICE:
            return buyer_cancelled_service()
        if self is AdjudicationReason.BUYER_FAILED_TO_DESCRIBE_ISSUE:
            return buyer_failed_to_describe_issue()
        if self is AdjudicationReason.BUYER_HAS_POSSESSION_OF_THE_MERCHANDISE_OR_SERVICE:
            return buyer_has_possession_of_the_merchandise_or_service()
        if self is AdjudicationReason.BUYER_MADE_NO_ATTEMPT_TO_RESOLVE_WITH_SELLER:
            return buyer_made_no_attempt_to_resolve_with_seller()
        if self is AdjudicationReason.BUYER_NOT_IN_POSSESSION_OF_ITEM_TO_RETURN:
            return buyer_not_in_possession_of_item_to_return()
        if self is AdjudicationReason.BUYER_PROVIDED_CREDIT_RECEIPT:
            return buyer_provided_credit_receipt()
        if self is AdjudicationReason.BUYER_RECEIVED_DUPLICATE_REFUND:
            return buyer_received_duplicate_refund()
        if self is AdjudicationReason.CANCELLED_PER_TERMS_OF_BILLING_AGREEMENT:
            return cancelled_per_terms_of_billing_agreement()
        if self is AdjudicationReason.CARD_NOT_STOLEN:
            return card_not_stolen()
        if self is AdjudicationReason.CARD_NOT_STOLEN_BEFORE_AUTH:
            return card_not_stolen_before_auth()
        if self is AdjudicationReason.CUSTOMER_RECOGNIZES_TRANSACTION:
            return customer_recognizes_transaction()
        if self is AdjudicationReason.DECISION_BASED_ON_AVAILABLE_INFORMATION:
            return decision_based_on_available_information()
        if self is AdjudicationReason.DELIVERY_AFTER_EXPECTED_DELIVERY_DATE:
            return delivery_after_expected_delivery_date()
        if self is AdjudicationReason.DELIVERY_DUE_WITHIN_EXPECTED_DELIVERY_DATE:
            return delivery_due_within_expected_delivery_date()
        if self is AdjudicationReason.DELIVERY_OR_SERVICE_REFUSED:
            return delivery_or_service_refused()
        if self is AdjudicationReason.DOCUMENTATION_MATCHES_AMOUNT_CHARGED:
            return documentation_matches_amount_charged()
        if self is AdjudicationReason.DOCUMENTATION_MATCHES_AMOUNT_IN_PAYPAL_ACCOUNT:
            return documentation_matches_amount_in_paypal_account()
        if self is AdjudicationReason.DUPLICATE_ADD_FUNDS:
            return duplicate_add_funds()
        if self is AdjudicationReason.EFFORTLESS_SELLER_PROTECTION:
            return effortless_seller_protection()
        if self is AdjudicationReason.IN_PERSON_DELIVERY:
            return in_person_delivery()
        if self is AdjudicationReason.INELIGIBLE_BUYER_PROTECTION_POLICY:
            return ineligible_buyer_protection_policy()
        if self is AdjudicationReason.INELIGIBLE_SELLER_PROTECTION_POLICY:
            return ineligible_seller_protection_policy()
        if self is AdjudicationReason.INQUIRY_OFFER_ITEM_REPLACED:
            return inquiry_offer_item_replaced()
        if self is AdjudicationReason.INQUIRY_OFFER_PARTIAL_REFUND:
            return inquiry_offer_partial_refund()
        if self is AdjudicationReason.INQUIRY_OFFER_REFUND_WITH_ITEM_RETURN:
            return inquiry_offer_refund_with_item_return()
        if self is AdjudicationReason.INQUIRY_OFFER_REFUND_WITH_REPLACEMENT:
            return inquiry_offer_refund_with_replacement()
        if self is AdjudicationReason.INVALID_APPEAL_REASON:
            return invalid_appeal_reason()
        if self is AdjudicationReason.INVALID_CHARGEBACK_SELLER_FAVOUR:
            return invalid_chargeback_seller_favour()
        if self is AdjudicationReason.INVALID_DELIVERY_PROOF:
            return invalid_delivery_proof()
        if self is AdjudicationReason.INVALID_DELIVERY_PROOF_SIGNATURE:
            return invalid_delivery_proof_signature()
        if self is AdjudicationReason.INVALID_DOCUMENTATION:
            return invalid_documentation()
        if self is AdjudicationReason.INVALID_PROOF_OF_SHIPMENT:
            return invalid_proof_of_shipment()
        if self is AdjudicationReason.INVALID_REFUND_PROOF:
            return invalid_refund_proof()
        if self is AdjudicationReason.INVALID_RETURN_DELIVERY_NO_SIGNATURE_PROOF:
            return invalid_return_delivery_no_signature_proof()
        if self is AdjudicationReason.INVALID_RETURN_DELIVERY_PROOF:
            return invalid_return_delivery_proof()
        if self is AdjudicationReason.INVALID_TRACKING:
            return invalid_tracking()
        if self is AdjudicationReason.ITEM_ALTERED_REPAIRED:
            return item_altered_repaired()
        if self is AdjudicationReason.ITEM_NOT_AS_ADVERTISED:
            return item_not_as_advertised()
        if self is AdjudicationReason.ITEM_NOT_AS_DESCRIBED:
            return item_not_as_described()
        if self is AdjudicationReason.ITEM_NOT_DAMAGED:
            return item_not_damaged()
        if self is AdjudicationReason.ITEM_NOT_DELIVERED:
            return item_not_delivered()
        if self is AdjudicationReason.ITEM_NOT_RETURNED_TO_SELLER:
            return item_not_returned_to_seller()
        if self is AdjudicationReason.ITEM_NOT_SHIPPED:
            return item_not_shipped()
        if self is AdjudicationReason.ITEM_OF_DIFFERENT_QUALITY_OR_QUANTITY:
            return item_of_different_quality_or_quantity()
        if self is AdjudicationReason.ITEM_OUT_OF_STOCK_AND_NOT_DELIVERED:
            return item_out_of_stock_and_not_delivered()
        if self is AdjudicationReason.ITEM_RETURNED_TO_SELLER:
            return item_returned_to_seller()
        if self is AdjudicationReason.ITEM_SERVICE_MISREPRESENTED:
            return item_service_misrepresented()
        if self is AdjudicationReason.ITEM_SERVICE_NOT_MISREPRESENTED:
            return item_service_not_misrepresented()
        if self is AdjudicationReason.ITEM_SERVICE_RECEIVED_BY_BUYER:
            return item_service_received_by_buyer()
        if self is AdjudicationReason.ITEM_SOLD_AS_DESCRIBED:
            return item_sold_as_described()
        if self is AdjudicationReason.ITEM_VALUE_UNAFFECTED:
            return item_value_unaffected()
        if self is AdjudicationReason.MULTIPLE_APPEALS_WITH_SAME_REASON:
            return multiple_appeals_with_same_reason()
        if self is AdjudicationReason.NO_DOCUMENTATION_FROM_BUYER:
            return no_documentation_from_buyer()
        if self is AdjudicationReason.NO_DOCUMENTATION_SUPPORTING_DUE_OF_CREDIT:
            return no_documentation_supporting_due_of_credit()
        if self is AdjudicationReason.NO_PROOF_OF_DELIVERY:
            return no_proof_of_delivery()
        if self is AdjudicationReason.NO_PROOF_OF_DELIVERY_INTANGIBLE:
            return no_proof_of_delivery_intangible()
        if self is AdjudicationReason.NO_PROTECTION_FOR_DIGITAL_GOODS_SERVICE:
            return no_protection_for_digital_goods_service()
        if self is AdjudicationReason.NO_RESPONSE_FROM_BUYER:
            return no_response_from_buyer()
        if self is AdjudicationReason.NO_RESPONSE_FROM_BUYER_FOR_ADDITIONAL_INFO_REQUEST:
            return no_response_from_buyer_for_additional_info_request()
        if self is AdjudicationReason.NO_SELLER_RESPONSE:
            return no_seller_response()
        if self is AdjudicationReason.NO_SELLER_RESPONSE_FOR_ADDITIONAL_INFO_REQUEST:
            return no_seller_response_for_additional_info_request()
        if self is AdjudicationReason.NO_VALID_SHIPMENT_PROOF:
            return no_valid_shipment_proof()
        if self is AdjudicationReason.NOT_A_BILLING_ERROR:
            return not_a_billing_error()
        if self is AdjudicationReason.NOT_AN_UNAUTHORIZED_TRANSACTION:
            return not_an_unauthorized_transaction()
        if self is AdjudicationReason.NOT_DUPLICATE_FUNDS_ADDED_ONCE:
            return not_duplicate_funds_added_once()
        if self is AdjudicationReason.NOT_DUPLICATE_FUNDS_WITHDRAWN_ONCE:
            return not_duplicate_funds_withdrawn_once()
        if self is AdjudicationReason.NOT_SHIPPED_TO_CORRECT_ADDRESS:
            return not_shipped_to_correct_address()
        if self is AdjudicationReason.PARTIAL_REFUND_ISSUED_FOR_MISSING_ITEMS:
            return partial_refund_issued_for_missing_items()
        if self is AdjudicationReason.PARTIAL_REFUND_OFFER_ACCEPTED:
            return partial_refund_offer_accepted()
        if self is AdjudicationReason.PAYMENT_REVERSED_ALREADY:
            return payment_reversed_already()
        if self is AdjudicationReason.POS_SUBMITTED_INSTEAD_OF_POD:
            return pos_submitted_instead_of_pod()
        if self is AdjudicationReason.PREAUTH_INSTALLMENT_DUE:
            return preauth_installment_due()
        if self is AdjudicationReason.PROOF_OF_BILLING_AFTER_CANCELLATION_ACCEPTED:
            return proof_of_billing_after_cancellation_accepted()
        if self is AdjudicationReason.PROOF_OF_DUPLICATE_DENIED_OR_INSUFFICIENT:
            return proof_of_duplicate_denied_or_insufficient()
        if self is AdjudicationReason.PROOF_OF_INCORRECT_TRANSACTION_AMOUNT_ACCEPTED:
            return proof_of_incorrect_transaction_amount_accepted()
        if self is AdjudicationReason.PROOF_OF_PAID_BY_OTHER_MEANS_NOT_SUBMITTED:
            return proof_of_paid_by_other_means_not_submitted()
        if self is AdjudicationReason.PROOF_OF_TRACKING_NOT_SUBMITTED:
            return proof_of_tracking_not_submitted()
        if self is AdjudicationReason.PROTECTED_BY_PAYPAL:
            return protected_by_paypal()
        if self is AdjudicationReason.REPRESENTED_BY_PAYPAL:
            return represented_by_paypal()
        if self is AdjudicationReason.SELLER_ACCEPTED_MULTIPLE_PAYMENTS:
            return seller_accepted_multiple_payments()
        if self is AdjudicationReason.SELLER_AGREED_REFUND_WITHOUT_RETURN:
            return seller_agreed_refund_without_return()
        if self is AdjudicationReason.SELLER_AGREED_TO_ISSUE_CREDIT:
            return seller_agreed_to_issue_credit()
        if self is AdjudicationReason.SELLER_ISSUED_CREDIT_TO_BUYER:
            return seller_issued_credit_to_buyer()
        if self is AdjudicationReason.SELLER_ISSUED_REFUND:
            return seller_issued_refund()
        if self is AdjudicationReason.SELLER_NOT_REACHABLE:
            return seller_not_reachable()
        if self is AdjudicationReason.SELLER_RECEIVED_PAYMENT_TWICE_OR_FOR_REPLACEMENT:
            return seller_received_payment_twice_or_for_replacement()
        if self is AdjudicationReason.SELLER_REFUSED_REFUND:
            return seller_refused_refund()
        if self is AdjudicationReason.SELLER_REFUSED_RETURN:
            return seller_refused_return()
        if self is AdjudicationReason.SELLER_SURCHARGED_BUYER:
            return seller_surcharged_buyer()
        if self is AdjudicationReason.SERVICE_NOT_COMPLETED_AS_AGREED:
            return service_not_completed_as_agreed()
        if self is AdjudicationReason.SHIPPING_COMPANY_WONT_SHIP:
            return shipping_company_wont_ship()
        if self is AdjudicationReason.TRACKING_PROOF_NOT_ENOUGH:
            return tracking_proof_not_enough()
        if self is AdjudicationReason.TRANSACTION_AUTHORIZED_BY_CARDHOLDER:
            return transaction_authorized_by_cardholder()
        if self is AdjudicationReason.TRANSACTION_CANCELLED_AFTER_AUTHORIZATION_DATE:
            return transaction_cancelled_after_authorization_date()
        if self is AdjudicationReason.TRANSACTION_CANCELLED_BEFORE_SHIPMENT_SERVICE_DATE:
            return transaction_cancelled_before_shipment_service_date()
        if self is AdjudicationReason.TRANSACTION_MATCHES_BUYER_SPENDING_PATTERN:
            return transaction_matches_buyer_spending_pattern()
        if self is AdjudicationReason.TRANSACTION_PROCESSED_CORRECTLY:
            return transaction_processed_correctly()
        if self is AdjudicationReason.TRUSTED_BUYER_PAYOUT:
            return trusted_buyer_payout()
        if self is AdjudicationReason.UNUSED_SHIPPING_LABEL:
            return unused_shipping_label()
        if self is AdjudicationReason.VALID_PROOF_OF_DELIVERY:
            return valid_proof_of_delivery()
        if self is AdjudicationReason.VALID_PROOF_OF_DELIVERY_WITH_SIGNATURE:
            return valid_proof_of_delivery_with_signature()
        if self is AdjudicationReason.VALID_PROOF_OF_REFUND:
            return valid_proof_of_refund()
        if self is AdjudicationReason.VALID_PROOF_SUPPORTING_CLAIM:
            return valid_proof_supporting_claim()
        if self is AdjudicationReason.VALID_RETURN_DELIVERY_PROOF:
            return valid_return_delivery_proof()
        if self is AdjudicationReason.VALID_RETURN_DELIVERY_PROOF_WITH_SIGNATURE:
            return valid_return_delivery_proof_with_signature()
        if self is AdjudicationReason.VALID_SHIPMENT_PROOF:
            return valid_shipment_proof()
        if self is AdjudicationReason.VALUE_AFFECTED_SIGNIFICANTLY:
            return value_affected_significantly()
        if self is AdjudicationReason.PROTECTION_POLICY_APPLIES:
            return protection_policy_applies()
        if self is AdjudicationReason.SNAD_DELAYED_FILING:
            return snad_delayed_filing()
        if self is AdjudicationReason.FUNDS_TRANSFERRED_TO_INCORRECT_RECIPIENT:
            return funds_transferred_to_incorrect_recipient()
