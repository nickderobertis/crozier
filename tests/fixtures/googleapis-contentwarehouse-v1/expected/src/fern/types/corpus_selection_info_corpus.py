

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CorpusSelectionInfoCorpus(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    LENS = "LENS"

    def visit(self, unknown: typing.Callable[[], T_Result], lens: typing.Callable[[], T_Result]) -> T_Result:
        if self is CorpusSelectionInfoCorpus.UNKNOWN:
            return unknown()
        if self is CorpusSelectionInfoCorpus.LENS:
            return lens()
