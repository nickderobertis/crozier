

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    WALLET_VIEW_DID = "wallet_view_did"
    """
    wallet_view_did
    """

    WALLET_MANAGE_KEYS = "wallet_manage_keys"
    """
    wallet_manage_keys
    """

    WALLET_USE_KEYS = "wallet_use_keys"
    """
    wallet_use_keys
    """

    WALLET_VIEW_OWN_CREDENTIALS = "wallet_view_own_credentials"
    """
    wallet_view_own_credentials
    """

    WALLET_VIEW_ALL_CREDENTIALS = "wallet_view_all_credentials"
    """
    wallet_view_all_credentials
    """

    WALLET_MANAGE_OWN_CREDENTIALS = "wallet_manage_own_credentials"
    """
    wallet_manage_own_credentials
    """

    WALLET_MANAGE_ALL_CREDENTIALS = "wallet_manage_all_credentials"
    """
    wallet_manage_all_credentials
    """

    WALLET_ISSUE_CREDENTIALS = "wallet_issue_credentials"
    """
    wallet_issue_credentials
    """

    WALLET_VIEW_PRESENTATIONS = "wallet_view_presentations"
    """
    wallet_view_presentations
    """

    READONLY_USER = "readonly_user"
    """
    readonly_user
    """

    def visit(
        self,
        wallet_view_did: typing.Callable[[], T_Result],
        wallet_manage_keys: typing.Callable[[], T_Result],
        wallet_use_keys: typing.Callable[[], T_Result],
        wallet_view_own_credentials: typing.Callable[[], T_Result],
        wallet_view_all_credentials: typing.Callable[[], T_Result],
        wallet_manage_own_credentials: typing.Callable[[], T_Result],
        wallet_manage_all_credentials: typing.Callable[[], T_Result],
        wallet_issue_credentials: typing.Callable[[], T_Result],
        wallet_view_presentations: typing.Callable[[], T_Result],
        readonly_user: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.WALLET_VIEW_DID:
            return wallet_view_did()
        if self is OauthScope.WALLET_MANAGE_KEYS:
            return wallet_manage_keys()
        if self is OauthScope.WALLET_USE_KEYS:
            return wallet_use_keys()
        if self is OauthScope.WALLET_VIEW_OWN_CREDENTIALS:
            return wallet_view_own_credentials()
        if self is OauthScope.WALLET_VIEW_ALL_CREDENTIALS:
            return wallet_view_all_credentials()
        if self is OauthScope.WALLET_MANAGE_OWN_CREDENTIALS:
            return wallet_manage_own_credentials()
        if self is OauthScope.WALLET_MANAGE_ALL_CREDENTIALS:
            return wallet_manage_all_credentials()
        if self is OauthScope.WALLET_ISSUE_CREDENTIALS:
            return wallet_issue_credentials()
        if self is OauthScope.WALLET_VIEW_PRESENTATIONS:
            return wallet_view_presentations()
        if self is OauthScope.READONLY_USER:
            return readonly_user()
