

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelEndpointType(enum.StrEnum):
    ASYNC = "async"
    SYNC = "sync"
    STREAMING = "streaming"

    def visit(
        self,
        async_: typing.Callable[[], T_Result],
        sync: typing.Callable[[], T_Result],
        streaming: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ModelEndpointType.ASYNC:
            return async_()
        if self is ModelEndpointType.SYNC:
            return sync()
        if self is ModelEndpointType.STREAMING:
            return streaming()
