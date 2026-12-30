

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusCode(enum.StrEnum):
    OK = "ok"
    DELIVERED = "delivered"
    PENDING = "pending"
    REMOTE = "remote"
    WRONG_PARTITION = "wrongPartition"
    BAD_REQUEST = "badRequest"
    UNAUTHENTICATED = "unauthenticated"
    INSUFFICIENT_CREDITS = "insufficientCredits"
    UNAUTHORIZED = "unauthorized"
    NOT_FOUND = "notFound"
    NOT_ALLOWED = "notAllowed"
    REJECTED = "rejected"
    EXPIRED = "expired"
    CONFLICT = "conflict"
    BAD_SIGNER_VERSION = "badSignerVersion"
    BAD_TIMESTAMP = "badTimestamp"
    BAD_URL_LENGTH = "badUrlLength"
    INCOMPLETE_CHAIN = "incompleteChain"
    INSUFFICIENT_BALANCE = "insufficientBalance"
    INTERNAL_ERROR = "internalError"
    UNKNOWN_ERROR = "unknownError"
    ENCODING_ERROR = "encodingError"
    FATAL_ERROR = "fatalError"
    NOT_READY = "notReady"
    WRONG_TYPE = "wrongType"
    NO_PEER = "noPeer"
    PEER_MISBEHAVED = "peerMisbehaved"
    INVALID_RECORD = "invalidRecord"

    def visit(
        self,
        ok: typing.Callable[[], T_Result],
        delivered: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        remote: typing.Callable[[], T_Result],
        wrong_partition: typing.Callable[[], T_Result],
        bad_request: typing.Callable[[], T_Result],
        unauthenticated: typing.Callable[[], T_Result],
        insufficient_credits: typing.Callable[[], T_Result],
        unauthorized: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
        not_allowed: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
        conflict: typing.Callable[[], T_Result],
        bad_signer_version: typing.Callable[[], T_Result],
        bad_timestamp: typing.Callable[[], T_Result],
        bad_url_length: typing.Callable[[], T_Result],
        incomplete_chain: typing.Callable[[], T_Result],
        insufficient_balance: typing.Callable[[], T_Result],
        internal_error: typing.Callable[[], T_Result],
        unknown_error: typing.Callable[[], T_Result],
        encoding_error: typing.Callable[[], T_Result],
        fatal_error: typing.Callable[[], T_Result],
        not_ready: typing.Callable[[], T_Result],
        wrong_type: typing.Callable[[], T_Result],
        no_peer: typing.Callable[[], T_Result],
        peer_misbehaved: typing.Callable[[], T_Result],
        invalid_record: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusCode.OK:
            return ok()
        if self is StatusCode.DELIVERED:
            return delivered()
        if self is StatusCode.PENDING:
            return pending()
        if self is StatusCode.REMOTE:
            return remote()
        if self is StatusCode.WRONG_PARTITION:
            return wrong_partition()
        if self is StatusCode.BAD_REQUEST:
            return bad_request()
        if self is StatusCode.UNAUTHENTICATED:
            return unauthenticated()
        if self is StatusCode.INSUFFICIENT_CREDITS:
            return insufficient_credits()
        if self is StatusCode.UNAUTHORIZED:
            return unauthorized()
        if self is StatusCode.NOT_FOUND:
            return not_found()
        if self is StatusCode.NOT_ALLOWED:
            return not_allowed()
        if self is StatusCode.REJECTED:
            return rejected()
        if self is StatusCode.EXPIRED:
            return expired()
        if self is StatusCode.CONFLICT:
            return conflict()
        if self is StatusCode.BAD_SIGNER_VERSION:
            return bad_signer_version()
        if self is StatusCode.BAD_TIMESTAMP:
            return bad_timestamp()
        if self is StatusCode.BAD_URL_LENGTH:
            return bad_url_length()
        if self is StatusCode.INCOMPLETE_CHAIN:
            return incomplete_chain()
        if self is StatusCode.INSUFFICIENT_BALANCE:
            return insufficient_balance()
        if self is StatusCode.INTERNAL_ERROR:
            return internal_error()
        if self is StatusCode.UNKNOWN_ERROR:
            return unknown_error()
        if self is StatusCode.ENCODING_ERROR:
            return encoding_error()
        if self is StatusCode.FATAL_ERROR:
            return fatal_error()
        if self is StatusCode.NOT_READY:
            return not_ready()
        if self is StatusCode.WRONG_TYPE:
            return wrong_type()
        if self is StatusCode.NO_PEER:
            return no_peer()
        if self is StatusCode.PEER_MISBEHAVED:
            return peer_misbehaved()
        if self is StatusCode.INVALID_RECORD:
            return invalid_record()
