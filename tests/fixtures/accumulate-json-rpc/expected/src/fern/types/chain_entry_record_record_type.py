

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChainEntryRecordRecordType(enum.StrEnum):
    CHAIN_ENTRY = "chainEntry"

    def visit(self, chain_entry: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChainEntryRecordRecordType.CHAIN_ENTRY:
            return chain_entry()
