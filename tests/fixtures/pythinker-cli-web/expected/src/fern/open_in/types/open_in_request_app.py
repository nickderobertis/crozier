

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class OpenInRequestApp(enum.StrEnum):
    FINDER = "finder"
    CURSOR = "cursor"
    VSCODE = "vscode"
    ITERM = "iterm"
    TERMINAL = "terminal"
    ANTIGRAVITY = "antigravity"

    def visit(
        self,
        finder: typing.Callable[[], T_Result],
        cursor: typing.Callable[[], T_Result],
        vscode: typing.Callable[[], T_Result],
        iterm: typing.Callable[[], T_Result],
        terminal: typing.Callable[[], T_Result],
        antigravity: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OpenInRequestApp.FINDER:
            return finder()
        if self is OpenInRequestApp.CURSOR:
            return cursor()
        if self is OpenInRequestApp.VSCODE:
            return vscode()
        if self is OpenInRequestApp.ITERM:
            return iterm()
        if self is OpenInRequestApp.TERMINAL:
            return terminal()
        if self is OpenInRequestApp.ANTIGRAVITY:
            return antigravity()
