

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_READ_SELLER = "https://uri.paypal.com/services/disputes/read-seller"
    """
    This privilege allows client to read and search a disputes of a merchant but gets only a limited and allowed set of fields back .
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_READ_BUYER = "https://uri.paypal.com/services/disputes/read-buyer"
    """
    This privilege allows client to read and search disputes but returns a limited and allowed set of fields back.
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_READ_EBAY = "https://uri.paypal.com/services/disputes/read-ebay"
    """
    This privilege allows client to read and search a disputes of an user but gets only a limited and allowed set of fields back to ebay.
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_READ = "https://uri.paypal.com/services/disputes/read"
    """
    This privilege allows client to read and search a dispute of an user with all fields.
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_WEBHOOKS = "https://uri.paypal.com/services/disputes/webhooks"
    """
    This privilege allows webhook platform to read a dispute event
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_CREATE = "https://uri.paypal.com/services/disputes/create"
    """
    This privilege allows client to validate eligibility and create a dispute on his transaction(s).
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_UPDATE_SELLER = "https://uri.paypal.com/services/disputes/update-seller"
    """
    This privilege allows client to update a dispute (Merchant actions).
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_UPDATE_BUYER = "https://uri.paypal.com/services/disputes/update-buyer"
    """
    This privilege allows client to update a dispute (customer actions).
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_REFERRED_DISPUTES_READWRITE = (
        "https://uri.paypal.com/services/referred-disputes/readwrite"
    )
    """
    This privilege allows client to read and update a referred dispute.
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_READ_PARTNER = "https://uri.paypal.com/services/disputes/read-partner"
    """
    This privilege allows client to read and search disputes but returns a limited and allowed set of fields back.
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_UPDATE_PARTNER = "https://uri.paypal.com/services/disputes/update-partner"
    """
    This privilege allows client to update a dispute (Partner actions).
    """

    def visit(
        self,
        https_uri_paypal_com_services_disputes_read_seller: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_disputes_read_buyer: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_disputes_read_ebay: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_disputes_read: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_disputes_webhooks: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_disputes_create: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_disputes_update_seller: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_disputes_update_buyer: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_referred_disputes_readwrite: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_disputes_read_partner: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_disputes_update_partner: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_READ_SELLER:
            return https_uri_paypal_com_services_disputes_read_seller()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_READ_BUYER:
            return https_uri_paypal_com_services_disputes_read_buyer()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_READ_EBAY:
            return https_uri_paypal_com_services_disputes_read_ebay()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_READ:
            return https_uri_paypal_com_services_disputes_read()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_WEBHOOKS:
            return https_uri_paypal_com_services_disputes_webhooks()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_CREATE:
            return https_uri_paypal_com_services_disputes_create()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_UPDATE_SELLER:
            return https_uri_paypal_com_services_disputes_update_seller()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_UPDATE_BUYER:
            return https_uri_paypal_com_services_disputes_update_buyer()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_REFERRED_DISPUTES_READWRITE:
            return https_uri_paypal_com_services_referred_disputes_readwrite()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_READ_PARTNER:
            return https_uri_paypal_com_services_disputes_read_partner()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_DISPUTES_UPDATE_PARTNER:
            return https_uri_paypal_com_services_disputes_update_partner()
