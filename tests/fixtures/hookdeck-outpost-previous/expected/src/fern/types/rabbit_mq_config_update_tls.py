

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RabbitMqConfigUpdateTls(enum.StrEnum):
    """
    Whether to use TLS connection (amqps).
    """

    TRUE = "true"
    FALSE = "false"

    def visit(self, true: typing.Callable[[], T_Result], false: typing.Callable[[], T_Result]) -> T_Result:
        if self is RabbitMqConfigUpdateTls.TRUE:
            return true()
        if self is RabbitMqConfigUpdateTls.FALSE:
            return false()
