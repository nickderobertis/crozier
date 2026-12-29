

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PersonAddressType(enum.StrEnum):
    """
    The address type under which the provided address is tagged.
    """

    HOME = "HOME"

    def visit(self, home: typing.Callable[[], T_Result]) -> T_Result:
        if self is PersonAddressType.HOME:
            return home()
