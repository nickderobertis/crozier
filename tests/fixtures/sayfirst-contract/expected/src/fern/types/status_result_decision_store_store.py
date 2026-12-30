

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusResultDecisionStoreStore(enum.StrEnum):
    FILE = "file"
    MEMORY = "memory"
    UNKNOWN = "unknown"

    def visit(
        self,
        file: typing.Callable[[], T_Result],
        memory: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusResultDecisionStoreStore.FILE:
            return file()
        if self is StatusResultDecisionStoreStore.MEMORY:
            return memory()
        if self is StatusResultDecisionStoreStore.UNKNOWN:
            return unknown()
