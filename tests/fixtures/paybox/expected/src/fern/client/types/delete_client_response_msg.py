

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteClientResponseMsg(enum.StrEnum):
    CLIENT_DELETED = "client deleted"

    def visit(self, client_deleted: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeleteClientResponseMsg.CLIENT_DELETED:
            return client_deleted()
