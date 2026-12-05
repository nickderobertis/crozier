

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchObject(enum.StrEnum):
    """
    The object type, which is always `batch`.
    """

    BATCH = "batch"

    def visit(self, batch: typing.Callable[[], T_Result]) -> T_Result:
        if self is BatchObject.BATCH:
            return batch()
