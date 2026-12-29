

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkerEnvItemSource(enum.StrEnum):
    DEFAULT = "default"
    GLOBAL = "global"
    AGENT = "agent"
    MISSING = "missing"
    ERROR = "error"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        global_: typing.Callable[[], T_Result],
        agent: typing.Callable[[], T_Result],
        missing: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkerEnvItemSource.DEFAULT:
            return default()
        if self is WorkerEnvItemSource.GLOBAL:
            return global_()
        if self is WorkerEnvItemSource.AGENT:
            return agent()
        if self is WorkerEnvItemSource.MISSING:
            return missing()
        if self is WorkerEnvItemSource.ERROR:
            return error()
