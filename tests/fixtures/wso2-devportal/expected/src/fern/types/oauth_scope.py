

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    OPENID = "openid"
    """
    Authorize access to user details
    """

    APIM_SUBSCRIBE = "apim:subscribe"
    """
    Subscribe API
    """

    APIM_API_KEY = "apim:api_key"
    """
    Generate API Keys
    """

    APIM_APP_MANAGE = "apim:app_manage"
    """
    Retrieve, Manage and Import, Export applications
    """

    APIM_SUB_MANAGE = "apim:sub_manage"
    """
    Retrieve, Manage subscriptions
    """

    APIM_STORE_SETTINGS = "apim:store_settings"
    """
    Retrieve Developer Portal settings
    """

    APIM_SUB_ALERT_MANAGE = "apim:sub_alert_manage"
    """
    Retrieve, subscribe and configure Developer Portal alert types
    """

    APIM_APP_IMPORT_EXPORT = "apim:app_import_export"
    """
    Import and export applications related operations
    """

    APIM_ADMIN = "apim:admin"
    """
    Manage all admin operations
    """

    def visit(
        self,
        openid: typing.Callable[[], T_Result],
        apim_subscribe: typing.Callable[[], T_Result],
        apim_api_key: typing.Callable[[], T_Result],
        apim_app_manage: typing.Callable[[], T_Result],
        apim_sub_manage: typing.Callable[[], T_Result],
        apim_store_settings: typing.Callable[[], T_Result],
        apim_sub_alert_manage: typing.Callable[[], T_Result],
        apim_app_import_export: typing.Callable[[], T_Result],
        apim_admin: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.OPENID:
            return openid()
        if self is OauthScope.APIM_SUBSCRIBE:
            return apim_subscribe()
        if self is OauthScope.APIM_API_KEY:
            return apim_api_key()
        if self is OauthScope.APIM_APP_MANAGE:
            return apim_app_manage()
        if self is OauthScope.APIM_SUB_MANAGE:
            return apim_sub_manage()
        if self is OauthScope.APIM_STORE_SETTINGS:
            return apim_store_settings()
        if self is OauthScope.APIM_SUB_ALERT_MANAGE:
            return apim_sub_alert_manage()
        if self is OauthScope.APIM_APP_IMPORT_EXPORT:
            return apim_app_import_export()
        if self is OauthScope.APIM_ADMIN:
            return apim_admin()
