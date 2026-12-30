

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExpertLabel(enum.StrEnum):
    """
    Enumeration for expert labels on drawings.
    """

    NORMAL = "normal"
    CONCERN = "concern"
    SEVERE = "severe"

    def visit(
        self,
        normal: typing.Callable[[], T_Result],
        concern: typing.Callable[[], T_Result],
        severe: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExpertLabel.NORMAL:
            return normal()
        if self is ExpertLabel.CONCERN:
            return concern()
        if self is ExpertLabel.SEVERE:
            return severe()
