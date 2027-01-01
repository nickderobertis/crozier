

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SetKeyRequestKeyType(enum.StrEnum):
    """
    The type of the key being updated.
    """

    CLIENT = "client"
    FEDERATED = "federated"

    def visit(self, client: typing.Callable[[], T_Result], federated: typing.Callable[[], T_Result]) -> T_Result:
        if self is SetKeyRequestKeyType.CLIENT:
            return client()
        if self is SetKeyRequestKeyType.FEDERATED:
            return federated()
