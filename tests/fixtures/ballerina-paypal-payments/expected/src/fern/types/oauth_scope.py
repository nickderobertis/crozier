

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    HTTPS_URI_PAYPAL_COM_SERVICES_PAYMENTS_PAYMENT_AUTHCAPTURE = (
        "https://uri.paypal.com/services/payments/payment/authcapture"
    )
    """
    Permission to do non-real time payments like capture on authorization
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_PAYMENTS_REFUND = "https://uri.paypal.com/services/payments/refund"
    """
    Permission to initiate a refund on a capture transaction
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_PAYMENTS_NON_REFERENCED_CREDIT = (
        "https://uri.paypal.com/services/payments/non-referenced-credit"
    )
    """
    Permission to initiate non referenced credit
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_PAYMENTS_REALTIMEPAYMENT = "https://uri.paypal.com/services/payments/realtimepayment"
    """
    Permission to do any real time payment, with support for sale/authorize/order intents
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_PAYMENTS_REVERSEPAYMENT = "https://uri.paypal.com/services/payments/reversepayment"
    """
    Permission to do any reverse payment
    """

    def visit(
        self,
        https_uri_paypal_com_services_payments_payment_authcapture: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_payments_refund: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_payments_non_referenced_credit: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_payments_realtimepayment: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_payments_reversepayment: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_PAYMENTS_PAYMENT_AUTHCAPTURE:
            return https_uri_paypal_com_services_payments_payment_authcapture()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_PAYMENTS_REFUND:
            return https_uri_paypal_com_services_payments_refund()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_PAYMENTS_NON_REFERENCED_CREDIT:
            return https_uri_paypal_com_services_payments_non_referenced_credit()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_PAYMENTS_REALTIMEPAYMENT:
            return https_uri_paypal_com_services_payments_realtimepayment()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_PAYMENTS_REVERSEPAYMENT:
            return https_uri_paypal_com_services_payments_reversepayment()
