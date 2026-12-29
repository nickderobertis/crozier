

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppInvitesSkippedItemReason(enum.StrEnum):
    """
    `self`: the caller's own address. `listed`: the address is on the list already, or named twice.
    """

    SELF = "self"
    LISTED = "listed"

    def visit(self, self_: typing.Callable[[], T_Result], listed: typing.Callable[[], T_Result]) -> T_Result:
        if self is AppInvitesSkippedItemReason.SELF:
            return self_()
        if self is AppInvitesSkippedItemReason.LISTED:
            return listed()
