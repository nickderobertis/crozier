

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KafkaConfigUpdateTls(enum.StrEnum):
    """
    Whether to enable TLS for the connection.
    """

    TRUE = "true"
    FALSE = "false"

    def visit(self, true: typing.Callable[[], T_Result], false: typing.Callable[[], T_Result]) -> T_Result:
        if self is KafkaConfigUpdateTls.TRUE:
            return true()
        if self is KafkaConfigUpdateTls.FALSE:
            return false()
