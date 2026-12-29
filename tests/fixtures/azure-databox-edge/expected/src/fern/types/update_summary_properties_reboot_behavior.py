

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateSummaryPropertiesRebootBehavior(enum.StrEnum):
    """
    Indicates if updates are available and at least one of the updates needs a reboot.
    """

    NEVER_REBOOTS = "NeverReboots"
    REQUIRES_REBOOT = "RequiresReboot"
    REQUEST_REBOOT = "RequestReboot"

    def visit(
        self,
        never_reboots: typing.Callable[[], T_Result],
        requires_reboot: typing.Callable[[], T_Result],
        request_reboot: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateSummaryPropertiesRebootBehavior.NEVER_REBOOTS:
            return never_reboots()
        if self is UpdateSummaryPropertiesRebootBehavior.REQUIRES_REBOOT:
            return requires_reboot()
        if self is UpdateSummaryPropertiesRebootBehavior.REQUEST_REBOOT:
            return request_reboot()
