

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderCondition(enum.StrEnum):
    """
    Why a provider failed, in terms a client can act on.

    The value is the wire form: lowercase, underscore-separated, and stable.
    """

    NETWORK_UNREACHABLE = "network_unreachable"
    PROVIDER_OVERLOADED = "provider_overloaded"
    UNAUTHENTICATED = "unauthenticated"
    THROTTLED = "throttled"
    USAGE_EXHAUSTED = "usage_exhausted"
    CREDITS_EXHAUSTED = "credits_exhausted"
    BUDGET_EXHAUSTED = "budget_exhausted"
    INVALID_REQUEST = "invalid_request"
    UNKNOWN = "unknown"

    def visit(
        self,
        network_unreachable: typing.Callable[[], T_Result],
        provider_overloaded: typing.Callable[[], T_Result],
        unauthenticated: typing.Callable[[], T_Result],
        throttled: typing.Callable[[], T_Result],
        usage_exhausted: typing.Callable[[], T_Result],
        credits_exhausted: typing.Callable[[], T_Result],
        budget_exhausted: typing.Callable[[], T_Result],
        invalid_request: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProviderCondition.NETWORK_UNREACHABLE:
            return network_unreachable()
        if self is ProviderCondition.PROVIDER_OVERLOADED:
            return provider_overloaded()
        if self is ProviderCondition.UNAUTHENTICATED:
            return unauthenticated()
        if self is ProviderCondition.THROTTLED:
            return throttled()
        if self is ProviderCondition.USAGE_EXHAUSTED:
            return usage_exhausted()
        if self is ProviderCondition.CREDITS_EXHAUSTED:
            return credits_exhausted()
        if self is ProviderCondition.BUDGET_EXHAUSTED:
            return budget_exhausted()
        if self is ProviderCondition.INVALID_REQUEST:
            return invalid_request()
        if self is ProviderCondition.UNKNOWN:
            return unknown()
