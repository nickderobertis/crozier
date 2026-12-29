

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResultSort(enum.StrEnum):
    """
    How the result rows are ordered.
    """

    GROUP = "group"
    MEASURE_ASCENDING = "measure_ascending"
    MEASURE_DESCENDING = "measure_descending"

    def visit(
        self,
        group: typing.Callable[[], T_Result],
        measure_ascending: typing.Callable[[], T_Result],
        measure_descending: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResultSort.GROUP:
            return group()
        if self is ResultSort.MEASURE_ASCENDING:
            return measure_ascending()
        if self is ResultSort.MEASURE_DESCENDING:
            return measure_descending()
