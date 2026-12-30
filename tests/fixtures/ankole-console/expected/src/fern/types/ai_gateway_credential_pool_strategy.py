

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AiGatewayCredentialPoolStrategy(enum.StrEnum):
    FILL_FIRST = "fill_first"
    ROUND_ROBIN = "round_robin"
    LEAST_USED = "least_used"
    RANDOM = "random"

    def visit(
        self,
        fill_first: typing.Callable[[], T_Result],
        round_robin: typing.Callable[[], T_Result],
        least_used: typing.Callable[[], T_Result],
        random: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AiGatewayCredentialPoolStrategy.FILL_FIRST:
            return fill_first()
        if self is AiGatewayCredentialPoolStrategy.ROUND_ROBIN:
            return round_robin()
        if self is AiGatewayCredentialPoolStrategy.LEAST_USED:
            return least_used()
        if self is AiGatewayCredentialPoolStrategy.RANDOM:
            return random()
