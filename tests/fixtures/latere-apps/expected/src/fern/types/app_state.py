

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppState(enum.StrEnum):
    """
    `paused` while the app is unpublished, by its owner or by the platform, which `settings.paused_by` names; `deleting` from the delete until the deletion has finished, after which the app is no longer answered.
    """

    ACTIVE = "active"
    PAUSED = "paused"
    DELETING = "deleting"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        deleting: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppState.ACTIVE:
            return active()
        if self is AppState.PAUSED:
            return paused()
        if self is AppState.DELETING:
            return deleting()
