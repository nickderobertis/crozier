

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventLspUpdatedType(enum.StrEnum):
    LSP_UPDATED = "lsp.updated"

    def visit(self, lsp_updated: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventLspUpdatedType.LSP_UPDATED:
            return lsp_updated()
