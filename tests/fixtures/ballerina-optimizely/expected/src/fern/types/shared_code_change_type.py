

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SharedCodeChangeType(enum.StrEnum):
    """
    The type of this change.
    """

    CUSTOM_CODE = "custom_code"
    CUSTOM_CSS = "custom_css"

    def visit(self, custom_code: typing.Callable[[], T_Result], custom_css: typing.Callable[[], T_Result]) -> T_Result:
        if self is SharedCodeChangeType.CUSTOM_CODE:
            return custom_code()
        if self is SharedCodeChangeType.CUSTOM_CSS:
            return custom_css()
