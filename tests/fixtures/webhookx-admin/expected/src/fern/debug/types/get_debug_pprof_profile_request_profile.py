

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetDebugPprofProfileRequestProfile(enum.StrEnum):
    ALLOCS = "allocs"
    BLOCK = "block"
    GOROUTINE = "goroutine"
    HEAP = "heap"
    MUTEX = "mutex"
    THREADCREATE = "threadcreate"
    CMDLINE = "cmdline"
    SYMBOL = "symbol"
    PROFILE = "profile"
    TRACE = "trace"

    def visit(
        self,
        allocs: typing.Callable[[], T_Result],
        block: typing.Callable[[], T_Result],
        goroutine: typing.Callable[[], T_Result],
        heap: typing.Callable[[], T_Result],
        mutex: typing.Callable[[], T_Result],
        threadcreate: typing.Callable[[], T_Result],
        cmdline: typing.Callable[[], T_Result],
        symbol: typing.Callable[[], T_Result],
        profile: typing.Callable[[], T_Result],
        trace: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetDebugPprofProfileRequestProfile.ALLOCS:
            return allocs()
        if self is GetDebugPprofProfileRequestProfile.BLOCK:
            return block()
        if self is GetDebugPprofProfileRequestProfile.GOROUTINE:
            return goroutine()
        if self is GetDebugPprofProfileRequestProfile.HEAP:
            return heap()
        if self is GetDebugPprofProfileRequestProfile.MUTEX:
            return mutex()
        if self is GetDebugPprofProfileRequestProfile.THREADCREATE:
            return threadcreate()
        if self is GetDebugPprofProfileRequestProfile.CMDLINE:
            return cmdline()
        if self is GetDebugPprofProfileRequestProfile.SYMBOL:
            return symbol()
        if self is GetDebugPprofProfileRequestProfile.PROFILE:
            return profile()
        if self is GetDebugPprofProfileRequestProfile.TRACE:
            return trace()
