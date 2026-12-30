

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ErrorEnvelopeErrorCode(enum.StrEnum):
    """
    Machine-readable error code — exhaustive enum in OpenAPI (`PartnerErrorCode`).
    """

    INVALID_REQUEST = "invalid_request"
    INVALID_JSON_BODY = "invalid_json_body"
    MISSING_API_KEY = "missing_api_key"
    INVALID_API_KEY = "invalid_api_key"
    API_KEY_REVOKED = "api_key_revoked"
    ACCOUNT_NOT_LINKED = "account_not_linked"
    ACCOUNT_REVOKED = "account_revoked"
    DEPOSIT_NOT_FOUND = "deposit_not_found"
    DEPOSIT_ACCESS_DENIED = "deposit_access_denied"
    CLIENT_NOT_FOUND = "client_not_found"
    CLIENT_ACCESS_DENIED = "client_access_denied"
    WEBHOOK_NOT_FOUND = "webhook_not_found"
    WEBHOOK_ACCESS_DENIED = "webhook_access_denied"
    CAPTURE_NOT_FOUND = "capture_not_found"
    DEPOSIT_ALREADY_CAPTURED = "deposit_already_captured"
    DEPOSIT_INVALID_STATUS = "deposit_invalid_status"
    DEPOSIT_MISSING_PAYMENT_METHOD = "deposit_missing_payment_method"
    DEPOSIT_MISSING_PAYMENT_INTENT = "deposit_missing_payment_intent"
    INVALID_CAPTURE_AMOUNT = "invalid_capture_amount"
    CAPTURE_AMOUNT_TOO_LOW = "capture_amount_too_low"
    CAPTURE_AMOUNT_EXCEEDS_DEPOSIT = "capture_amount_exceeds_deposit"
    ACCOUNT_NOT_CAPTURE_READY = "account_not_capture_ready"
    PAYMENT_PROCESSOR_UNAVAILABLE = "payment_processor_unavailable"
    PAYMENT_PROCESSOR_ERROR = "payment_processor_error"
    INVALID_CLIENT_ID = "invalid_client_id"
    CLIENT_NOT_LINKED_TO_DEPOSIT = "client_not_linked_to_deposit"
    SCORING_NOT_FOUND = "scoring_not_found"
    INVALID_IDEMPOTENCY_KEY = "invalid_idempotency_key"
    IDEMPOTENCY_KEY_CONFLICT = "idempotency_key_conflict"
    REDIS_UNAVAILABLE = "redis_unavailable"
    RATE_LIMITED = "rate_limited"
    INTERNAL_ERROR = "internal_error"
    BAD_GATEWAY = "bad_gateway"
    INVALID_PARAMS = "invalid_params"
    PARTNER_NOT_FOUND = "partner_not_found"
    MISSING_CONNECT_SECRET = "missing_connect_secret"
    INVALID_SIGNATURE = "invalid_signature"
    EXPIRED = "expired"

    def visit(
        self,
        invalid_request: typing.Callable[[], T_Result],
        invalid_json_body: typing.Callable[[], T_Result],
        missing_api_key: typing.Callable[[], T_Result],
        invalid_api_key: typing.Callable[[], T_Result],
        api_key_revoked: typing.Callable[[], T_Result],
        account_not_linked: typing.Callable[[], T_Result],
        account_revoked: typing.Callable[[], T_Result],
        deposit_not_found: typing.Callable[[], T_Result],
        deposit_access_denied: typing.Callable[[], T_Result],
        client_not_found: typing.Callable[[], T_Result],
        client_access_denied: typing.Callable[[], T_Result],
        webhook_not_found: typing.Callable[[], T_Result],
        webhook_access_denied: typing.Callable[[], T_Result],
        capture_not_found: typing.Callable[[], T_Result],
        deposit_already_captured: typing.Callable[[], T_Result],
        deposit_invalid_status: typing.Callable[[], T_Result],
        deposit_missing_payment_method: typing.Callable[[], T_Result],
        deposit_missing_payment_intent: typing.Callable[[], T_Result],
        invalid_capture_amount: typing.Callable[[], T_Result],
        capture_amount_too_low: typing.Callable[[], T_Result],
        capture_amount_exceeds_deposit: typing.Callable[[], T_Result],
        account_not_capture_ready: typing.Callable[[], T_Result],
        payment_processor_unavailable: typing.Callable[[], T_Result],
        payment_processor_error: typing.Callable[[], T_Result],
        invalid_client_id: typing.Callable[[], T_Result],
        client_not_linked_to_deposit: typing.Callable[[], T_Result],
        scoring_not_found: typing.Callable[[], T_Result],
        invalid_idempotency_key: typing.Callable[[], T_Result],
        idempotency_key_conflict: typing.Callable[[], T_Result],
        redis_unavailable: typing.Callable[[], T_Result],
        rate_limited: typing.Callable[[], T_Result],
        internal_error: typing.Callable[[], T_Result],
        bad_gateway: typing.Callable[[], T_Result],
        invalid_params: typing.Callable[[], T_Result],
        partner_not_found: typing.Callable[[], T_Result],
        missing_connect_secret: typing.Callable[[], T_Result],
        invalid_signature: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ErrorEnvelopeErrorCode.INVALID_REQUEST:
            return invalid_request()
        if self is ErrorEnvelopeErrorCode.INVALID_JSON_BODY:
            return invalid_json_body()
        if self is ErrorEnvelopeErrorCode.MISSING_API_KEY:
            return missing_api_key()
        if self is ErrorEnvelopeErrorCode.INVALID_API_KEY:
            return invalid_api_key()
        if self is ErrorEnvelopeErrorCode.API_KEY_REVOKED:
            return api_key_revoked()
        if self is ErrorEnvelopeErrorCode.ACCOUNT_NOT_LINKED:
            return account_not_linked()
        if self is ErrorEnvelopeErrorCode.ACCOUNT_REVOKED:
            return account_revoked()
        if self is ErrorEnvelopeErrorCode.DEPOSIT_NOT_FOUND:
            return deposit_not_found()
        if self is ErrorEnvelopeErrorCode.DEPOSIT_ACCESS_DENIED:
            return deposit_access_denied()
        if self is ErrorEnvelopeErrorCode.CLIENT_NOT_FOUND:
            return client_not_found()
        if self is ErrorEnvelopeErrorCode.CLIENT_ACCESS_DENIED:
            return client_access_denied()
        if self is ErrorEnvelopeErrorCode.WEBHOOK_NOT_FOUND:
            return webhook_not_found()
        if self is ErrorEnvelopeErrorCode.WEBHOOK_ACCESS_DENIED:
            return webhook_access_denied()
        if self is ErrorEnvelopeErrorCode.CAPTURE_NOT_FOUND:
            return capture_not_found()
        if self is ErrorEnvelopeErrorCode.DEPOSIT_ALREADY_CAPTURED:
            return deposit_already_captured()
        if self is ErrorEnvelopeErrorCode.DEPOSIT_INVALID_STATUS:
            return deposit_invalid_status()
        if self is ErrorEnvelopeErrorCode.DEPOSIT_MISSING_PAYMENT_METHOD:
            return deposit_missing_payment_method()
        if self is ErrorEnvelopeErrorCode.DEPOSIT_MISSING_PAYMENT_INTENT:
            return deposit_missing_payment_intent()
        if self is ErrorEnvelopeErrorCode.INVALID_CAPTURE_AMOUNT:
            return invalid_capture_amount()
        if self is ErrorEnvelopeErrorCode.CAPTURE_AMOUNT_TOO_LOW:
            return capture_amount_too_low()
        if self is ErrorEnvelopeErrorCode.CAPTURE_AMOUNT_EXCEEDS_DEPOSIT:
            return capture_amount_exceeds_deposit()
        if self is ErrorEnvelopeErrorCode.ACCOUNT_NOT_CAPTURE_READY:
            return account_not_capture_ready()
        if self is ErrorEnvelopeErrorCode.PAYMENT_PROCESSOR_UNAVAILABLE:
            return payment_processor_unavailable()
        if self is ErrorEnvelopeErrorCode.PAYMENT_PROCESSOR_ERROR:
            return payment_processor_error()
        if self is ErrorEnvelopeErrorCode.INVALID_CLIENT_ID:
            return invalid_client_id()
        if self is ErrorEnvelopeErrorCode.CLIENT_NOT_LINKED_TO_DEPOSIT:
            return client_not_linked_to_deposit()
        if self is ErrorEnvelopeErrorCode.SCORING_NOT_FOUND:
            return scoring_not_found()
        if self is ErrorEnvelopeErrorCode.INVALID_IDEMPOTENCY_KEY:
            return invalid_idempotency_key()
        if self is ErrorEnvelopeErrorCode.IDEMPOTENCY_KEY_CONFLICT:
            return idempotency_key_conflict()
        if self is ErrorEnvelopeErrorCode.REDIS_UNAVAILABLE:
            return redis_unavailable()
        if self is ErrorEnvelopeErrorCode.RATE_LIMITED:
            return rate_limited()
        if self is ErrorEnvelopeErrorCode.INTERNAL_ERROR:
            return internal_error()
        if self is ErrorEnvelopeErrorCode.BAD_GATEWAY:
            return bad_gateway()
        if self is ErrorEnvelopeErrorCode.INVALID_PARAMS:
            return invalid_params()
        if self is ErrorEnvelopeErrorCode.PARTNER_NOT_FOUND:
            return partner_not_found()
        if self is ErrorEnvelopeErrorCode.MISSING_CONNECT_SECRET:
            return missing_connect_secret()
        if self is ErrorEnvelopeErrorCode.INVALID_SIGNATURE:
            return invalid_signature()
        if self is ErrorEnvelopeErrorCode.EXPIRED:
            return expired()
