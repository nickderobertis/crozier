

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderServiceRecordMode(enum.StrEnum):
    SYNC = "sync"
    ASYNC = "async"

    def visit(self, sync: typing.Callable[[], T_Result], async_: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderServiceRecordMode.SYNC:
            return sync()
        if self is ProviderServiceRecordMode.ASYNC:
            return async_()
