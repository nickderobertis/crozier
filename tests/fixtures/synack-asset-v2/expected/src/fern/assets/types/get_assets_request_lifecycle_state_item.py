

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAssetsRequestLifecycleStateItem(enum.StrEnum):
    CONFIRMED = "confirmed"
    UNCONFIRMED = "unconfirmed"
    ARCHIVED = "archived"
    IGNORED = "ignored"

    def visit(
        self,
        confirmed: typing.Callable[[], T_Result],
        unconfirmed: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
        ignored: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAssetsRequestLifecycleStateItem.CONFIRMED:
            return confirmed()
        if self is GetAssetsRequestLifecycleStateItem.UNCONFIRMED:
            return unconfirmed()
        if self is GetAssetsRequestLifecycleStateItem.ARCHIVED:
            return archived()
        if self is GetAssetsRequestLifecycleStateItem.IGNORED:
            return ignored()
