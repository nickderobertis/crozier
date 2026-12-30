

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunAdmission(enum.StrEnum):
    """
    Whether the gateway would admit a run right now - the execution-ready fact.

    ``ready`` means execution-ready: a reachable worker and a provider that is
    both installed and credentialed, so this staged gate and the
    credential-aware gate launch applies agree, rather than admitting a run and
    reserving capacity for it that the latter then refuses.
    ``deferred`` means gateway-ready but not yet execution-ready - the worker is
    cold or starting and will start on demand. It remains informational on the
    readiness surface, while staged ``prepare`` admission refuses it fail-closed.
    ``blocked`` means a hard gateway dependency (the database) is unavailable.
    """

    READY = "ready"
    DEFERRED = "deferred"
    BLOCKED = "blocked"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        deferred: typing.Callable[[], T_Result],
        blocked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RunAdmission.READY:
            return ready()
        if self is RunAdmission.DEFERRED:
            return deferred()
        if self is RunAdmission.BLOCKED:
            return blocked()
