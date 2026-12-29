

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActivityItemDetailType(enum.StrEnum):
    STANDALONE = "standalone"
    BATCH = "batch"
    STREAM = "stream"

    def visit(
        self,
        standalone: typing.Callable[[], T_Result],
        batch: typing.Callable[[], T_Result],
        stream: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActivityItemDetailType.STANDALONE:
            return standalone()
        if self is ActivityItemDetailType.BATCH:
            return batch()
        if self is ActivityItemDetailType.STREAM:
            return stream()
