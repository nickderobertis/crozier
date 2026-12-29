

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    HTTPS_URI_PAYPAL_COM_SERVICES_CUSTOMER_PARTNER = "https://uri.paypal.com/services/customer/partner"
    """
    Manage seller resources.
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_CUSTOMER_PARTNER_REFERRALS_READWRITE = (
        "https://uri.paypal.com/services/customer/partner-referrals/readwrite"
    )
    """
    Manage external referral data with PayPal
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_CUSTOMER_PARTNER_REFERRALS = (
        "https://uri.paypal.com/services/customer/partner-referrals"
    )
    """
    Manage referral data shared by Partner with PayPal. To be used by only internal apps
    """

    def visit(
        self,
        https_uri_paypal_com_services_customer_partner: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_customer_partner_referrals_readwrite: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_customer_partner_referrals: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_CUSTOMER_PARTNER:
            return https_uri_paypal_com_services_customer_partner()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_CUSTOMER_PARTNER_REFERRALS_READWRITE:
            return https_uri_paypal_com_services_customer_partner_referrals_readwrite()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_CUSTOMER_PARTNER_REFERRALS:
            return https_uri_paypal_com_services_customer_partner_referrals()
