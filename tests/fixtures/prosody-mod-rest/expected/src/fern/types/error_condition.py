

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ErrorCondition(enum.StrEnum):
    """
    Specific error condition.
    """

    BAD_REQUEST = "bad-request"
    CONFLICT = "conflict"
    FEATURE_NOT_IMPLEMENTED = "feature-not-implemented"
    FORBIDDEN = "forbidden"
    GONE = "gone"
    INTERNAL_SERVER_ERROR = "internal-server-error"
    ITEM_NOT_FOUND = "item-not-found"
    JID_MALFORMED = "jid-malformed"
    NOT_ACCEPTABLE = "not-acceptable"
    NOT_ALLOWED = "not-allowed"
    NOT_AUTHORIZED = "not-authorized"
    POLICY_VIOLATION = "policy-violation"
    RECIPIENT_UNAVAILABLE = "recipient-unavailable"
    REDIRECT = "redirect"
    REGISTRATION_REQUIRED = "registration-required"
    REMOTE_SERVER_NOT_FOUND = "remote-server-not-found"
    REMOTE_SERVER_TIMEOUT = "remote-server-timeout"
    RESOURCE_CONSTRAINT = "resource-constraint"
    SERVICE_UNAVAILABLE = "service-unavailable"
    SUBSCRIPTION_REQUIRED = "subscription-required"
    UNDEFINED_CONDITION = "undefined-condition"
    UNEXPECTED_REQUEST = "unexpected-request"

    def visit(
        self,
        bad_request: typing.Callable[[], T_Result],
        conflict: typing.Callable[[], T_Result],
        feature_not_implemented: typing.Callable[[], T_Result],
        forbidden: typing.Callable[[], T_Result],
        gone: typing.Callable[[], T_Result],
        internal_server_error: typing.Callable[[], T_Result],
        item_not_found: typing.Callable[[], T_Result],
        jid_malformed: typing.Callable[[], T_Result],
        not_acceptable: typing.Callable[[], T_Result],
        not_allowed: typing.Callable[[], T_Result],
        not_authorized: typing.Callable[[], T_Result],
        policy_violation: typing.Callable[[], T_Result],
        recipient_unavailable: typing.Callable[[], T_Result],
        redirect: typing.Callable[[], T_Result],
        registration_required: typing.Callable[[], T_Result],
        remote_server_not_found: typing.Callable[[], T_Result],
        remote_server_timeout: typing.Callable[[], T_Result],
        resource_constraint: typing.Callable[[], T_Result],
        service_unavailable: typing.Callable[[], T_Result],
        subscription_required: typing.Callable[[], T_Result],
        undefined_condition: typing.Callable[[], T_Result],
        unexpected_request: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ErrorCondition.BAD_REQUEST:
            return bad_request()
        if self is ErrorCondition.CONFLICT:
            return conflict()
        if self is ErrorCondition.FEATURE_NOT_IMPLEMENTED:
            return feature_not_implemented()
        if self is ErrorCondition.FORBIDDEN:
            return forbidden()
        if self is ErrorCondition.GONE:
            return gone()
        if self is ErrorCondition.INTERNAL_SERVER_ERROR:
            return internal_server_error()
        if self is ErrorCondition.ITEM_NOT_FOUND:
            return item_not_found()
        if self is ErrorCondition.JID_MALFORMED:
            return jid_malformed()
        if self is ErrorCondition.NOT_ACCEPTABLE:
            return not_acceptable()
        if self is ErrorCondition.NOT_ALLOWED:
            return not_allowed()
        if self is ErrorCondition.NOT_AUTHORIZED:
            return not_authorized()
        if self is ErrorCondition.POLICY_VIOLATION:
            return policy_violation()
        if self is ErrorCondition.RECIPIENT_UNAVAILABLE:
            return recipient_unavailable()
        if self is ErrorCondition.REDIRECT:
            return redirect()
        if self is ErrorCondition.REGISTRATION_REQUIRED:
            return registration_required()
        if self is ErrorCondition.REMOTE_SERVER_NOT_FOUND:
            return remote_server_not_found()
        if self is ErrorCondition.REMOTE_SERVER_TIMEOUT:
            return remote_server_timeout()
        if self is ErrorCondition.RESOURCE_CONSTRAINT:
            return resource_constraint()
        if self is ErrorCondition.SERVICE_UNAVAILABLE:
            return service_unavailable()
        if self is ErrorCondition.SUBSCRIPTION_REQUIRED:
            return subscription_required()
        if self is ErrorCondition.UNDEFINED_CONDITION:
            return undefined_condition()
        if self is ErrorCondition.UNEXPECTED_REQUEST:
            return unexpected_request()
