

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClientObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    CLIENT = "client"

    def visit(self, client: typing.Callable[[], T_Result]) -> T_Result:
        if self is ClientObject.CLIENT:
            return client()
