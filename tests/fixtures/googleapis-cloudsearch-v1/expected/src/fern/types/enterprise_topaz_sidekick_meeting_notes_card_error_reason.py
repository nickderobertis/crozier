

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickMeetingNotesCardErrorReason(enum.StrEnum):
    """
    The reason why create-meeting-notes failed.
    """

    NONE = "NONE"
    NOT_OWNER = "NOT_OWNER"
    UNKNOWN = "UNKNOWN"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        not_owner: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickMeetingNotesCardErrorReason.NONE:
            return none()
        if self is EnterpriseTopazSidekickMeetingNotesCardErrorReason.NOT_OWNER:
            return not_owner()
        if self is EnterpriseTopazSidekickMeetingNotesCardErrorReason.UNKNOWN:
            return unknown()
