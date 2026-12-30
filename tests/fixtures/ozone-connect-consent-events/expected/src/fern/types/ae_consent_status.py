

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeConsentStatus(enum.StrEnum):
    """
    Specifies the status of a payment consent.

    | Consent Status| State Type| Description|
    |---------------|-----------|------|
    | AwaitingAuthorization | Pending | The consent is awaiting authorization.|
    | Authorized | In Use | The consent has been successfully authorized.|
    | Rejected | Terminal | The unauthorized consent has been rejected at the LFI.|
    | Revoked | Terminal | The consent has been revoked at the TPP or LFI.|
    | Expired | Terminal | The consent is now expired.|
    | Consumed | Terminal | The consented action(s) have either been completed successfully.|
    | Suspended | In Use | The consent has been suspended, pending further enquiries.|
    """

    AWAITING_AUTHORIZATION = "AwaitingAuthorization"
    AUTHORIZED = "Authorized"
    REJECTED = "Rejected"
    REVOKED = "Revoked"
    EXPIRED = "Expired"
    CONSUMED = "Consumed"
    SUSPENDED = "Suspended"

    def visit(
        self,
        awaiting_authorization: typing.Callable[[], T_Result],
        authorized: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        revoked: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        consumed: typing.Callable[[], T_Result],
        suspended: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeConsentStatus.AWAITING_AUTHORIZATION:
            return awaiting_authorization()
        if self is AeConsentStatus.AUTHORIZED:
            return authorized()
        if self is AeConsentStatus.REJECTED:
            return rejected()
        if self is AeConsentStatus.REVOKED:
            return revoked()
        if self is AeConsentStatus.EXPIRED:
            return expired()
        if self is AeConsentStatus.CONSUMED:
            return consumed()
        if self is AeConsentStatus.SUSPENDED:
            return suspended()
