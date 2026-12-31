

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActivitySort(enum.StrEnum):
    LATEST_FIRST = "LATEST_FIRST"
    EARLIEST_FIRST = "EARLIEST_FIRST"

    def visit(
        self, latest_first: typing.Callable[[], T_Result], earliest_first: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ActivitySort.LATEST_FIRST:
            return latest_first()
        if self is ActivitySort.EARLIEST_FIRST:
            return earliest_first()
