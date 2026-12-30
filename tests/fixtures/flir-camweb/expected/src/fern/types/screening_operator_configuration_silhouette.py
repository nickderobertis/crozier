

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScreeningOperatorConfigurationSilhouette(enum.StrEnum):
    """
    Silhouette presented on stream
    """

    NONE = "none"
    FULL = "full"
    SMALLER = "smaller"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
        smaller: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ScreeningOperatorConfigurationSilhouette.NONE:
            return none()
        if self is ScreeningOperatorConfigurationSilhouette.FULL:
            return full()
        if self is ScreeningOperatorConfigurationSilhouette.SMALLER:
            return smaller()
