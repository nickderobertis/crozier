

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionKind(enum.StrEnum):
    WEBHOOK = "webhook"
    EMAIL = "email"

    def visit(self, webhook: typing.Callable[[], T_Result], email: typing.Callable[[], T_Result]) -> T_Result:
        if self is ActionKind.WEBHOOK:
            return webhook()
        if self is ActionKind.EMAIL:
            return email()
