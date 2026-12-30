

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ControlKind(enum.StrEnum):
    """
    Provider-native control category without cross-provider semantics.
    """

    MODEL_CONFIG = "model_config"
    THOUGHT_LEVEL = "thought_level"
    SERVICE_TIER = "service_tier"
    OTHER = "other"

    def visit(
        self,
        model_config: typing.Callable[[], T_Result],
        thought_level: typing.Callable[[], T_Result],
        service_tier: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ControlKind.MODEL_CONFIG:
            return model_config()
        if self is ControlKind.THOUGHT_LEVEL:
            return thought_level()
        if self is ControlKind.SERVICE_TIER:
            return service_tier()
        if self is ControlKind.OTHER:
            return other()
