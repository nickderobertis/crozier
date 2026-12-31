

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetLifecycleState(enum.StrEnum):
    """
    Indicates the asset position in asset lifecycle FSM.
    """

    CONFIRMED = "confirmed"
    UNCONFIRMED = "unconfirmed"
    IGNORED = "ignored"
    ARCHIVED = "archived"

    def visit(
        self,
        confirmed: typing.Callable[[], T_Result],
        unconfirmed: typing.Callable[[], T_Result],
        ignored: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetLifecycleState.CONFIRMED:
            return confirmed()
        if self is AssetLifecycleState.UNCONFIRMED:
            return unconfirmed()
        if self is AssetLifecycleState.IGNORED:
            return ignored()
        if self is AssetLifecycleState.ARCHIVED:
            return archived()
