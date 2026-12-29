

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Error403ErrorCodeZero(enum.StrEnum):
    ACCESS_TOKEN_INVALID_SCOPE = "AccessToken.InvalidScope"
    CONSENT_TRANSIENT_ACCOUNT_ACCESS_FAILURE = "Consent.TransientAccountAccessFailure"
    CONSENT_ACCOUNT_TEMPORARILY_BLOCKED = "Consent.AccountTemporarilyBlocked"
    CONSENT_PERMANENT_ACCOUNT_ACCESS_FAILURE = "Consent.PermanentAccountAccessFailure"
    GENERIC_RECOVERABLE_ERROR = "GenericRecoverableError"
    GENERIC_ERROR = "GenericError"

    def visit(
        self,
        access_token_invalid_scope: typing.Callable[[], T_Result],
        consent_transient_account_access_failure: typing.Callable[[], T_Result],
        consent_account_temporarily_blocked: typing.Callable[[], T_Result],
        consent_permanent_account_access_failure: typing.Callable[[], T_Result],
        generic_recoverable_error: typing.Callable[[], T_Result],
        generic_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Error403ErrorCodeZero.ACCESS_TOKEN_INVALID_SCOPE:
            return access_token_invalid_scope()
        if self is Error403ErrorCodeZero.CONSENT_TRANSIENT_ACCOUNT_ACCESS_FAILURE:
            return consent_transient_account_access_failure()
        if self is Error403ErrorCodeZero.CONSENT_ACCOUNT_TEMPORARILY_BLOCKED:
            return consent_account_temporarily_blocked()
        if self is Error403ErrorCodeZero.CONSENT_PERMANENT_ACCOUNT_ACCESS_FAILURE:
            return consent_permanent_account_access_failure()
        if self is Error403ErrorCodeZero.GENERIC_RECOVERABLE_ERROR:
            return generic_recoverable_error()
        if self is Error403ErrorCodeZero.GENERIC_ERROR:
            return generic_error()
