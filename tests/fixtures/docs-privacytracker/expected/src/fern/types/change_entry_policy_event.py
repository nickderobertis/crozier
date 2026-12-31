

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangeEntryPolicyEvent(enum.StrEnum):
    """
    On `privacy-policy` entries. Only a `changed` event is flagged as a
    change or notified, and only while
    `flag.notifications.types.policy_updates` is on. Snapshots flagged
    by earlier versions can also hold `first` or `error`.
    """

    FIRST = "first"
    SAME = "same"
    CHANGED = "changed"
    ERROR = "error"

    def visit(
        self,
        first: typing.Callable[[], T_Result],
        same: typing.Callable[[], T_Result],
        changed: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChangeEntryPolicyEvent.FIRST:
            return first()
        if self is ChangeEntryPolicyEvent.SAME:
            return same()
        if self is ChangeEntryPolicyEvent.CHANGED:
            return changed()
        if self is ChangeEntryPolicyEvent.ERROR:
            return error()
