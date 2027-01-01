

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FeatureHealthEventTypeEnum(enum.StrEnum):
    """
    * `UNHEALTHY` - Unhealthy
    * `HEALTHY` - Healthy
    """

    UNHEALTHY = "UNHEALTHY"
    HEALTHY = "HEALTHY"

    def visit(self, unhealthy: typing.Callable[[], T_Result], healthy: typing.Callable[[], T_Result]) -> T_Result:
        if self is FeatureHealthEventTypeEnum.UNHEALTHY:
            return unhealthy()
        if self is FeatureHealthEventTypeEnum.HEALTHY:
            return healthy()
