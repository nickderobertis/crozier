

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FocusWorkflow(enum.StrEnum):
    """
    Inferred from audience + goals when omitted on write, collapsing to
    `custom` where the answer is ambiguous. `other_handoff` is what
    unlocks audit-bundle export.
    """

    SELF_MONITOR = "self_monitor"
    SELF_CLEANUP = "self_cleanup"
    OTHER_HANDOFF = "other_handoff"
    OTHER_MONITOR = "other_monitor"
    CUSTOM = "custom"

    def visit(
        self,
        self_monitor: typing.Callable[[], T_Result],
        self_cleanup: typing.Callable[[], T_Result],
        other_handoff: typing.Callable[[], T_Result],
        other_monitor: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FocusWorkflow.SELF_MONITOR:
            return self_monitor()
        if self is FocusWorkflow.SELF_CLEANUP:
            return self_cleanup()
        if self is FocusWorkflow.OTHER_HANDOFF:
            return other_handoff()
        if self is FocusWorkflow.OTHER_MONITOR:
            return other_monitor()
        if self is FocusWorkflow.CUSTOM:
            return custom()
