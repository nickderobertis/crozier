

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OauthScope(enum.StrEnum):
    PROSODY_RESTRICTED = "prosody:restricted"
    """
    Restricted account
    """

    PROSODY_USER = "prosody:user"
    """
    Regular user privileges
    """

    PROSODY_ADMIN = "prosody:admin"
    """
    Administrator privileges
    """

    PROSODY_OPERATOR = "prosody:operator"
    """
    Server operator privileges
    """

    def visit(
        self,
        prosody_restricted: typing.Callable[[], T_Result],
        prosody_user: typing.Callable[[], T_Result],
        prosody_admin: typing.Callable[[], T_Result],
        prosody_operator: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OauthScope.PROSODY_RESTRICTED:
            return prosody_restricted()
        if self is OauthScope.PROSODY_USER:
            return prosody_user()
        if self is OauthScope.PROSODY_ADMIN:
            return prosody_admin()
        if self is OauthScope.PROSODY_OPERATOR:
            return prosody_operator()
