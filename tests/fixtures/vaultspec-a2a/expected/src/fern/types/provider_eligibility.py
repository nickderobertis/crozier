

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderEligibility(enum.StrEnum):
    """
    Whether at least one subprocess provider can actually run on this host.

    Computed through the credential-aware readiness probe: the configured
    credential is checked first, then command resolvability. The probe is still
    no-instantiation - no provider is constructed and no subprocess is spawned
    to determine it - but a resolvable launch command is not on its own
    sufficient, because a provider whose binary is installed with its
    credential absent cannot run. Codex is the deliberate exception: its auth
    is a file-based persisted session rather than a configured secret, so it
    gates on command resolvability alone.
    """

    ELIGIBLE = "eligible"
    INELIGIBLE = "ineligible"

    def visit(self, eligible: typing.Callable[[], T_Result], ineligible: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderEligibility.ELIGIBLE:
            return eligible()
        if self is ProviderEligibility.INELIGIBLE:
            return ineligible()
