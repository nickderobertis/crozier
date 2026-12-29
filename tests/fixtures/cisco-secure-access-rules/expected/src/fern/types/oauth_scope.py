

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    POLICIES_APPLICATIONLISTS_WRITE = "policies.applicationlists:write"
    """
    Write policies application lists
    """

    POLICIES_APPLICATIONLISTS_READ = "policies.applicationlists:read"
    """
    Read policies application lists
    """

    POLICIES_SETTINGS_WRITE = "policies.settings:write"
    """
    Write policies global rule settings
    """

    POLICIES_SETTINGS_READ = "policies.settings:read"
    """
    Read policies global rule settings
    """

    POLICIES_RULES_READ = "policies.rules:read"
    """
    Read policies access rules
    """

    POLICIES_RULES_WRITE = "policies.rules:write"
    """
    Write policies access rules
    """

    def visit(
        self,
        policies_applicationlists_write: typing.Callable[[], T_Result],
        policies_applicationlists_read: typing.Callable[[], T_Result],
        policies_settings_write: typing.Callable[[], T_Result],
        policies_settings_read: typing.Callable[[], T_Result],
        policies_rules_read: typing.Callable[[], T_Result],
        policies_rules_write: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.POLICIES_APPLICATIONLISTS_WRITE:
            return policies_applicationlists_write()
        if self is OauthScope.POLICIES_APPLICATIONLISTS_READ:
            return policies_applicationlists_read()
        if self is OauthScope.POLICIES_SETTINGS_WRITE:
            return policies_settings_write()
        if self is OauthScope.POLICIES_SETTINGS_READ:
            return policies_settings_read()
        if self is OauthScope.POLICIES_RULES_READ:
            return policies_rules_read()
        if self is OauthScope.POLICIES_RULES_WRITE:
            return policies_rules_write()
