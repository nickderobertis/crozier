

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VisionModel(enum.StrEnum):
    """
    Enumeration for vision models.
    """

    VIT = "vit"

    def visit(self, vit: typing.Callable[[], T_Result]) -> T_Result:
        if self is VisionModel.VIT:
            return vit()
