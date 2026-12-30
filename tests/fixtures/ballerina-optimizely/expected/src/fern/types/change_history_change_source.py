

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangeHistoryChangeSource(enum.StrEnum):
    """
    Origin of the current revision.
    """

    UI = "ui"
    API = "api"

    def visit(self, ui: typing.Callable[[], T_Result], api: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChangeHistoryChangeSource.UI:
            return ui()
        if self is ChangeHistoryChangeSource.API:
            return api()
