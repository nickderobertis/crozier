

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BrainDreamResponseResultStatus(enum.StrEnum):
    ENQUEUED = "enqueued"
    ALREADY_PENDING = "already_pending"

    def visit(
        self, enqueued: typing.Callable[[], T_Result], already_pending: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is BrainDreamResponseResultStatus.ENQUEUED:
            return enqueued()
        if self is BrainDreamResponseResultStatus.ALREADY_PENDING:
            return already_pending()
