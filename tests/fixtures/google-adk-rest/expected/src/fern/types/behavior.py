

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Behavior(enum.StrEnum):
    """
    Specifies the function Behavior.

    If not specified, the system keeps the current function call behavior. This
    field is currently only supported by the BidiGenerateContent method.
    """

    UNSPECIFIED = "UNSPECIFIED"
    BLOCKING = "BLOCKING"
    NON_BLOCKING = "NON_BLOCKING"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        blocking: typing.Callable[[], T_Result],
        non_blocking: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Behavior.UNSPECIFIED:
            return unspecified()
        if self is Behavior.BLOCKING:
            return blocking()
        if self is Behavior.NON_BLOCKING:
            return non_blocking()
