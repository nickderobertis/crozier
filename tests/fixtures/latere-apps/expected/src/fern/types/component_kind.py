

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ComponentKind(enum.StrEnum):
    STATIC = "static"
    SERVICE = "service"
    WORKER = "worker"
    CRON = "cron"

    def visit(
        self,
        static: typing.Callable[[], T_Result],
        service: typing.Callable[[], T_Result],
        worker: typing.Callable[[], T_Result],
        cron: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ComponentKind.STATIC:
            return static()
        if self is ComponentKind.SERVICE:
            return service()
        if self is ComponentKind.WORKER:
            return worker()
        if self is ComponentKind.CRON:
            return cron()
