

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ContextVectorCreateRequestMode(enum.StrEnum):
    EXISTING = "existing"
    ADD_COLUMN = "add_column"

    def visit(self, existing: typing.Callable[[], T_Result], add_column: typing.Callable[[], T_Result]) -> T_Result:
        if self is ContextVectorCreateRequestMode.EXISTING:
            return existing()
        if self is ContextVectorCreateRequestMode.ADD_COLUMN:
            return add_column()
