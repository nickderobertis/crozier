

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiMovementCapabilitiesMobility(enum.StrEnum):
    """
    Indicates how much the device moves around. E.g., TV has a low mobility level, while Auto has a very high level.
    """

    UNSPECIFIED = "UNSPECIFIED"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    VERY_HIGH = "VERY_HIGH"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
        very_high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiMovementCapabilitiesMobility.UNSPECIFIED:
            return unspecified()
        if self is AssistantApiMovementCapabilitiesMobility.LOW:
            return low()
        if self is AssistantApiMovementCapabilitiesMobility.MEDIUM:
            return medium()
        if self is AssistantApiMovementCapabilitiesMobility.HIGH:
            return high()
        if self is AssistantApiMovementCapabilitiesMobility.VERY_HIGH:
            return very_high()
