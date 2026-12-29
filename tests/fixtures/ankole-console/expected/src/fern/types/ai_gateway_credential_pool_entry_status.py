

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AiGatewayCredentialPoolEntryStatus(enum.StrEnum):
    OK = "ok"
    EXHAUSTED = "exhausted"
    DEAD = "dead"
    DISABLED = "disabled"

    def visit(
        self,
        ok: typing.Callable[[], T_Result],
        exhausted: typing.Callable[[], T_Result],
        dead: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AiGatewayCredentialPoolEntryStatus.OK:
            return ok()
        if self is AiGatewayCredentialPoolEntryStatus.EXHAUSTED:
            return exhausted()
        if self is AiGatewayCredentialPoolEntryStatus.DEAD:
            return dead()
        if self is AiGatewayCredentialPoolEntryStatus.DISABLED:
            return disabled()
