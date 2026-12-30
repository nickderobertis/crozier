

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SameSitePolicy(enum.StrEnum):
    """
    Cookie SameSite 策略
    """

    STRICT = "Strict"
    LAX = "Lax"
    NONE = "None"

    def visit(
        self,
        strict: typing.Callable[[], T_Result],
        lax: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SameSitePolicy.STRICT:
            return strict()
        if self is SameSitePolicy.LAX:
            return lax()
        if self is SameSitePolicy.NONE:
            return none()
