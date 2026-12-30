

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActivityItemType(enum.StrEnum):
    STANDALONE = "standalone"
    BATCH = "batch"
    STREAM = "stream"

    def visit(
        self,
        standalone: typing.Callable[[], T_Result],
        batch: typing.Callable[[], T_Result],
        stream: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActivityItemType.STANDALONE:
            return standalone()
        if self is ActivityItemType.BATCH:
            return batch()
        if self is ActivityItemType.STREAM:
            return stream()
