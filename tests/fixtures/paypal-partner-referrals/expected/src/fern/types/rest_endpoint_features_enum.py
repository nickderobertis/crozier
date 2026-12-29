

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RestEndpointFeaturesEnum(enum.StrEnum):
    """
    The REST endpoint.
    """

    PAYOUTS = "PAYOUTS"
    PAYMENT = "PAYMENT"
    REFUND = "REFUND"
    FUTURE_PAYMENT = "FUTURE_PAYMENT"
    DIRECT_PAYMENT = "DIRECT_PAYMENT"
    PARTNER_FEE = "PARTNER_FEE"
    DELAY_FUNDS_DISBURSEMENT = "DELAY_FUNDS_DISBURSEMENT"
    READ_SELLER_DISPUTE = "READ_SELLER_DISPUTE"
    UPDATE_SELLER_DISPUTE = "UPDATE_SELLER_DISPUTE"
    ADVANCED_TRANSACTIONS_SEARCH = "ADVANCED_TRANSACTIONS_SEARCH"
    SWEEP_FUNDS_EXTERNAL_SINK = "SWEEP_FUNDS_EXTERNAL_SINK"
    ACCESS_MERCHANT_INFORMATION = "ACCESS_MERCHANT_INFORMATION"
    TRACKING_SHIPMENT_READWRITE = "TRACKING_SHIPMENT_READWRITE"
    INVOICE_READ_WRITE = "INVOICE_READ_WRITE"
    DISPUTE_READ_BUYER = "DISPUTE_READ_BUYER"
    UPDATE_CUSTOMER_DISPUTES = "UPDATE_CUSTOMER_DISPUTES"
    VAULT = "VAULT"
    BILLING_AGREEMENT = "BILLING_AGREEMENT"
    WITHDRAWALS = "WITHDRAWALS"
    LINKED_FINANCIAL_INSTRUMENTS = "LINKED_FINANCIAL_INSTRUMENTS"
    USER_PROFILE = "USER_PROFILE"
    TRANSACTION_RISK_DATA = "TRANSACTION_RISK_DATA"
    PAYPAL_BALANCE = "PAYPAL_BALANCE"
    EXCHANGE_CURRENCY = "EXCHANGE_CURRENCY"

    def visit(
        self,
        payouts: typing.Callable[[], T_Result],
        payment: typing.Callable[[], T_Result],
        refund: typing.Callable[[], T_Result],
        future_payment: typing.Callable[[], T_Result],
        direct_payment: typing.Callable[[], T_Result],
        partner_fee: typing.Callable[[], T_Result],
        delay_funds_disbursement: typing.Callable[[], T_Result],
        read_seller_dispute: typing.Callable[[], T_Result],
        update_seller_dispute: typing.Callable[[], T_Result],
        advanced_transactions_search: typing.Callable[[], T_Result],
        sweep_funds_external_sink: typing.Callable[[], T_Result],
        access_merchant_information: typing.Callable[[], T_Result],
        tracking_shipment_readwrite: typing.Callable[[], T_Result],
        invoice_read_write: typing.Callable[[], T_Result],
        dispute_read_buyer: typing.Callable[[], T_Result],
        update_customer_disputes: typing.Callable[[], T_Result],
        vault: typing.Callable[[], T_Result],
        billing_agreement: typing.Callable[[], T_Result],
        withdrawals: typing.Callable[[], T_Result],
        linked_financial_instruments: typing.Callable[[], T_Result],
        user_profile: typing.Callable[[], T_Result],
        transaction_risk_data: typing.Callable[[], T_Result],
        paypal_balance: typing.Callable[[], T_Result],
        exchange_currency: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RestEndpointFeaturesEnum.PAYOUTS:
            return payouts()
        if self is RestEndpointFeaturesEnum.PAYMENT:
            return payment()
        if self is RestEndpointFeaturesEnum.REFUND:
            return refund()
        if self is RestEndpointFeaturesEnum.FUTURE_PAYMENT:
            return future_payment()
        if self is RestEndpointFeaturesEnum.DIRECT_PAYMENT:
            return direct_payment()
        if self is RestEndpointFeaturesEnum.PARTNER_FEE:
            return partner_fee()
        if self is RestEndpointFeaturesEnum.DELAY_FUNDS_DISBURSEMENT:
            return delay_funds_disbursement()
        if self is RestEndpointFeaturesEnum.READ_SELLER_DISPUTE:
            return read_seller_dispute()
        if self is RestEndpointFeaturesEnum.UPDATE_SELLER_DISPUTE:
            return update_seller_dispute()
        if self is RestEndpointFeaturesEnum.ADVANCED_TRANSACTIONS_SEARCH:
            return advanced_transactions_search()
        if self is RestEndpointFeaturesEnum.SWEEP_FUNDS_EXTERNAL_SINK:
            return sweep_funds_external_sink()
        if self is RestEndpointFeaturesEnum.ACCESS_MERCHANT_INFORMATION:
            return access_merchant_information()
        if self is RestEndpointFeaturesEnum.TRACKING_SHIPMENT_READWRITE:
            return tracking_shipment_readwrite()
        if self is RestEndpointFeaturesEnum.INVOICE_READ_WRITE:
            return invoice_read_write()
        if self is RestEndpointFeaturesEnum.DISPUTE_READ_BUYER:
            return dispute_read_buyer()
        if self is RestEndpointFeaturesEnum.UPDATE_CUSTOMER_DISPUTES:
            return update_customer_disputes()
        if self is RestEndpointFeaturesEnum.VAULT:
            return vault()
        if self is RestEndpointFeaturesEnum.BILLING_AGREEMENT:
            return billing_agreement()
        if self is RestEndpointFeaturesEnum.WITHDRAWALS:
            return withdrawals()
        if self is RestEndpointFeaturesEnum.LINKED_FINANCIAL_INSTRUMENTS:
            return linked_financial_instruments()
        if self is RestEndpointFeaturesEnum.USER_PROFILE:
            return user_profile()
        if self is RestEndpointFeaturesEnum.TRANSACTION_RISK_DATA:
            return transaction_risk_data()
        if self is RestEndpointFeaturesEnum.PAYPAL_BALANCE:
            return paypal_balance()
        if self is RestEndpointFeaturesEnum.EXCHANGE_CURRENCY:
            return exchange_currency()
