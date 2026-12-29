

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Error400ErrorCodeZero(enum.StrEnum):
    CONSENT_INVALID = "Consent.Invalid"
    CONSENT_BUSINESS_RULE_VIOLATION = "Consent.BusinessRuleViolation"
    CONSENT_FAILS_CONTROL_PARAMETERS = "Consent.FailsControlParameters"
    CONSENT_INVALID_USER_IDENTIFIER = "Consent.InvalidUserIdentifier"
    JWS_INVALID_SIGNATURE = "JWS.InvalidSignature"
    JWS_MALFORMED = "JWS.Malformed"
    JWS_INVALID_CLAIM = "JWS.InvalidClaim"
    JWS_INVALID_HEADER = "JWS.InvalidHeader"
    JWE_DECRYPTION_ERROR = "JWE.DecryptionError"
    JWE_INVALID_HEADER = "JWE.InvalidHeader"
    GENERIC_RECOVERABLE_ERROR = "GenericRecoverableError"
    GENERIC_ERROR = "GenericError"
    EVENT_UNEXPECTED_EVENT = "Event.UnexpectedEvent"
    BODY_INVALID_FORMAT = "Body.InvalidFormat"
    RESOURCE_INVALID_FORMAT = "Resource.InvalidFormat"

    def visit(
        self,
        consent_invalid: typing.Callable[[], T_Result],
        consent_business_rule_violation: typing.Callable[[], T_Result],
        consent_fails_control_parameters: typing.Callable[[], T_Result],
        consent_invalid_user_identifier: typing.Callable[[], T_Result],
        jws_invalid_signature: typing.Callable[[], T_Result],
        jws_malformed: typing.Callable[[], T_Result],
        jws_invalid_claim: typing.Callable[[], T_Result],
        jws_invalid_header: typing.Callable[[], T_Result],
        jwe_decryption_error: typing.Callable[[], T_Result],
        jwe_invalid_header: typing.Callable[[], T_Result],
        generic_recoverable_error: typing.Callable[[], T_Result],
        generic_error: typing.Callable[[], T_Result],
        event_unexpected_event: typing.Callable[[], T_Result],
        body_invalid_format: typing.Callable[[], T_Result],
        resource_invalid_format: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Error400ErrorCodeZero.CONSENT_INVALID:
            return consent_invalid()
        if self is Error400ErrorCodeZero.CONSENT_BUSINESS_RULE_VIOLATION:
            return consent_business_rule_violation()
        if self is Error400ErrorCodeZero.CONSENT_FAILS_CONTROL_PARAMETERS:
            return consent_fails_control_parameters()
        if self is Error400ErrorCodeZero.CONSENT_INVALID_USER_IDENTIFIER:
            return consent_invalid_user_identifier()
        if self is Error400ErrorCodeZero.JWS_INVALID_SIGNATURE:
            return jws_invalid_signature()
        if self is Error400ErrorCodeZero.JWS_MALFORMED:
            return jws_malformed()
        if self is Error400ErrorCodeZero.JWS_INVALID_CLAIM:
            return jws_invalid_claim()
        if self is Error400ErrorCodeZero.JWS_INVALID_HEADER:
            return jws_invalid_header()
        if self is Error400ErrorCodeZero.JWE_DECRYPTION_ERROR:
            return jwe_decryption_error()
        if self is Error400ErrorCodeZero.JWE_INVALID_HEADER:
            return jwe_invalid_header()
        if self is Error400ErrorCodeZero.GENERIC_RECOVERABLE_ERROR:
            return generic_recoverable_error()
        if self is Error400ErrorCodeZero.GENERIC_ERROR:
            return generic_error()
        if self is Error400ErrorCodeZero.EVENT_UNEXPECTED_EVENT:
            return event_unexpected_event()
        if self is Error400ErrorCodeZero.BODY_INVALID_FORMAT:
            return body_invalid_format()
        if self is Error400ErrorCodeZero.RESOURCE_INVALID_FORMAT:
            return resource_invalid_format()
