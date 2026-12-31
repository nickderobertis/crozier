

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateKeyRequestKeyType(enum.StrEnum):
    """
    The type of key to create. Defaults to "auth" if omitted.
    """

    AUTH = "auth"
    CLIENT = "client"
    FEDERATED = "federated"

    def visit(
        self,
        auth: typing.Callable[[], T_Result],
        client: typing.Callable[[], T_Result],
        federated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateKeyRequestKeyType.AUTH:
            return auth()
        if self is CreateKeyRequestKeyType.CLIENT:
            return client()
        if self is CreateKeyRequestKeyType.FEDERATED:
            return federated()
