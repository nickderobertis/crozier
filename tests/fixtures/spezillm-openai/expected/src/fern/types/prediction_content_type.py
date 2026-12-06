

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PredictionContentType(enum.StrEnum):
    """
    The type of the predicted content you want to provide. This type is
    currently always `content`.
    """

    CONTENT = "content"

    def visit(self, content: typing.Callable[[], T_Result]) -> T_Result:
        if self is PredictionContentType.CONTENT:
            return content()
