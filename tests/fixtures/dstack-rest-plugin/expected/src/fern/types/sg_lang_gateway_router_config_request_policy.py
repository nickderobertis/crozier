

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SgLangGatewayRouterConfigRequestPolicy(enum.StrEnum):
    """
    The routing policy. Deprecated: prefer setting policy in the service's router config. Options: `random`, `round_robin`, `cache_aware`, `power_of_two`
    """

    RANDOM = "random"
    ROUND_ROBIN = "round_robin"
    CACHE_AWARE = "cache_aware"
    POWER_OF_TWO = "power_of_two"

    def visit(
        self,
        random: typing.Callable[[], T_Result],
        round_robin: typing.Callable[[], T_Result],
        cache_aware: typing.Callable[[], T_Result],
        power_of_two: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SgLangGatewayRouterConfigRequestPolicy.RANDOM:
            return random()
        if self is SgLangGatewayRouterConfigRequestPolicy.ROUND_ROBIN:
            return round_robin()
        if self is SgLangGatewayRouterConfigRequestPolicy.CACHE_AWARE:
            return cache_aware()
        if self is SgLangGatewayRouterConfigRequestPolicy.POWER_OF_TWO:
            return power_of_two()
