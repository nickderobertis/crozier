

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetCriticality(enum.StrEnum):
    """
    Indicates importance of the asset to the customer.
    """

    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    UNDEFINED = "undefined"

    def visit(
        self,
        high: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        undefined: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetCriticality.HIGH:
            return high()
        if self is AssetCriticality.MEDIUM:
            return medium()
        if self is AssetCriticality.LOW:
            return low()
        if self is AssetCriticality.UNDEFINED:
            return undefined()
