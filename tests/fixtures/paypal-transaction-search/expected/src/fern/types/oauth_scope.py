

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    HTTPS_URI_PAYPAL_COM_SERVICES_REPORTING_SEARCH_READ = "https://uri.paypal.com/services/reporting/search/read"
    """
    Transactions Search
    """

    HTTPS_URI_PAYPAL_COM_SERVICES_REPORTING_BALANCES_READ = "https://uri.paypal.com/services/reporting/balances/read"
    """
    List Balances
    """

    def visit(
        self,
        https_uri_paypal_com_services_reporting_search_read: typing.Callable[[], T_Result],
        https_uri_paypal_com_services_reporting_balances_read: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_REPORTING_SEARCH_READ:
            return https_uri_paypal_com_services_reporting_search_read()
        if self is OauthScope.HTTPS_URI_PAYPAL_COM_SERVICES_REPORTING_BALANCES_READ:
            return https_uri_paypal_com_services_reporting_balances_read()
