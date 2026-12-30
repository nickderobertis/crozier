

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    OPENID = "openid"
    """
    Request the openid scope.
    """

    PROFILE = "profile"
    """
    Request the profile scope.
    """

    EMAIL = "email"
    """
    Request the email scope.
    """

    ROLES = "roles"
    """
    Request the roles scope.
    """

    def visit(
        self,
        openid: typing.Callable[[], T_Result],
        profile: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        roles: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.OPENID:
            return openid()
        if self is OauthScope.PROFILE:
            return profile()
        if self is OauthScope.EMAIL:
            return email()
        if self is OauthScope.ROLES:
            return roles()
