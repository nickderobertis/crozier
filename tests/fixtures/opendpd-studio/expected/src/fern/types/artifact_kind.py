

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ArtifactKind(enum.StrEnum):
    CHECKPOINT = "checkpoint"
    LOG_HISTORY = "log_history"
    LOG_BEST = "log_best"
    WORKER_LOG = "worker_log"
    DPD_OUTPUT = "dpd_output"
    PLOT = "plot"
    CONFIG = "config"
    PROVENANCE = "provenance"
    EVENTS = "events"
    RESULT = "result"
    EXPORT = "export"
    OTHER = "other"

    def visit(
        self,
        checkpoint: typing.Callable[[], T_Result],
        log_history: typing.Callable[[], T_Result],
        log_best: typing.Callable[[], T_Result],
        worker_log: typing.Callable[[], T_Result],
        dpd_output: typing.Callable[[], T_Result],
        plot: typing.Callable[[], T_Result],
        config: typing.Callable[[], T_Result],
        provenance: typing.Callable[[], T_Result],
        events: typing.Callable[[], T_Result],
        result: typing.Callable[[], T_Result],
        export: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ArtifactKind.CHECKPOINT:
            return checkpoint()
        if self is ArtifactKind.LOG_HISTORY:
            return log_history()
        if self is ArtifactKind.LOG_BEST:
            return log_best()
        if self is ArtifactKind.WORKER_LOG:
            return worker_log()
        if self is ArtifactKind.DPD_OUTPUT:
            return dpd_output()
        if self is ArtifactKind.PLOT:
            return plot()
        if self is ArtifactKind.CONFIG:
            return config()
        if self is ArtifactKind.PROVENANCE:
            return provenance()
        if self is ArtifactKind.EVENTS:
            return events()
        if self is ArtifactKind.RESULT:
            return result()
        if self is ArtifactKind.EXPORT:
            return export()
        if self is ArtifactKind.OTHER:
            return other()
