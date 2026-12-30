

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TriggerInletKind(enum.StrEnum):
    WEBHOOK = "webhook"
    MAIL = "mail"

    def visit(self, webhook: typing.Callable[[], T_Result], mail: typing.Callable[[], T_Result]) -> T_Result:
        if self is TriggerInletKind.WEBHOOK:
            return webhook()
        if self is TriggerInletKind.MAIL:
            return mail()
