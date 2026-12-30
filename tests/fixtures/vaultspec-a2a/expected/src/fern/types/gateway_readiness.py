

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GatewayReadiness(enum.StrEnum):
    """
    Whether a live gateway with a valid database is ready to be attached.

    Independent of worker state: a live gateway with a valid database and a cold,
    startable worker is ``ready``. A gateway-owned dependency failure - an invalid
    or unreachable database - is ``not_ready``.
    """

    READY = "ready"
    NOT_READY = "not_ready"

    def visit(self, ready: typing.Callable[[], T_Result], not_ready: typing.Callable[[], T_Result]) -> T_Result:
        if self is GatewayReadiness.READY:
            return ready()
        if self is GatewayReadiness.NOT_READY:
            return not_ready()
