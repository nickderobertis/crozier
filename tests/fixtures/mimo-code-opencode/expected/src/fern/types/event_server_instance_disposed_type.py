

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventServerInstanceDisposedType(enum.StrEnum):
    SERVER_INSTANCE_DISPOSED = "server.instance.disposed"

    def visit(self, server_instance_disposed: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventServerInstanceDisposedType.SERVER_INSTANCE_DISPOSED:
            return server_instance_disposed()
