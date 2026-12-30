

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateEmbeddingMigrationRequestStatus(enum.StrEnum):
    PLANNED = "planned"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"

    def visit(
        self,
        planned: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateEmbeddingMigrationRequestStatus.PLANNED:
            return planned()
        if self is UpdateEmbeddingMigrationRequestStatus.RUNNING:
            return running()
        if self is UpdateEmbeddingMigrationRequestStatus.COMPLETED:
            return completed()
        if self is UpdateEmbeddingMigrationRequestStatus.FAILED:
            return failed()
