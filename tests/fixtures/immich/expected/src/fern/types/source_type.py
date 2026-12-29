

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SourceType(enum.StrEnum):
    """
    Face detection source type
    """

    MACHINE_LEARNING = "machine-learning"
    EXIF = "exif"
    MANUAL = "manual"

    def visit(
        self,
        machine_learning: typing.Callable[[], T_Result],
        exif: typing.Callable[[], T_Result],
        manual: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SourceType.MACHINE_LEARNING:
            return machine_learning()
        if self is SourceType.EXIF:
            return exif()
        if self is SourceType.MANUAL:
            return manual()
