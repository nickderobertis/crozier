

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventLspClientDiagnosticsType(enum.StrEnum):
    LSP_CLIENT_DIAGNOSTICS = "lsp.client.diagnostics"

    def visit(self, lsp_client_diagnostics: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventLspClientDiagnosticsType.LSP_CLIENT_DIAGNOSTICS:
            return lsp_client_diagnostics()
