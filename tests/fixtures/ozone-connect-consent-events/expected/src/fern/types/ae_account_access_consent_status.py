

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeAccountAccessConsentStatus(enum.StrEnum):
    """
    Consent Status is set to either Authorized ,Revoked ,Rejected or AwaitingAuthorization
    """

    AUTHORIZED = "Authorized"
    AWAITING_AUTHORIZATION = "AwaitingAuthorization"
    REJECTED = "Rejected"
    REVOKED = "Revoked"
    EXPIRED = "Expired"
    SUSPENDED = "Suspended"

    def visit(
        self,
        authorized: typing.Callable[[], T_Result],
        awaiting_authorization: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeAccountAccessConsentStatus.AUTHORIZED:
            return authorized()
        if self is AeAccountAccessConsentStatus.AWAITING_AUTHORIZATION:
            return awaiting_authorization()
        if self is AeAccountAccessConsentStatus.REJECTED:
            return rejected()
        if self is AeAccountAccessConsentStatus.REVOKED:
            return revoked()
        if self is AeAccountAccessConsentStatus.EXPIRED:
            return expired()
        if self is AeAccountAccessConsentStatus.SUSPENDED:
            return suspended()
