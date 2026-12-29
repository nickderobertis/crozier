

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexEntryRecordRecordType(enum.StrEnum):
    INDEX_ENTRY = "indexEntry"

    def visit(self, index_entry: typing.Callable[[], T_Result]) -> T_Result:
        if self is IndexEntryRecordRecordType.INDEX_ENTRY:
            return index_entry()
