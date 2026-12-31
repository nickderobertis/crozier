

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NotificationSubType(enum.StrEnum):
    """
    Notification sub-type
    """

    ERRAND = "ERRAND"
    DECISION = "DECISION"
    ATTACHMENT = "ATTACHMENT"
    STAKEHOLDER = "STAKEHOLDER"
    PARAMETER = "PARAMETER"
    MESSAGE = "MESSAGE"
    SYSTEM = "SYSTEM"

    def visit(
        self,
        errand: typing.Callable[[], T_Result],
        decision: typing.Callable[[], T_Result],
        attachment: typing.Callable[[], T_Result],
        stakeholder: typing.Callable[[], T_Result],
        parameter: typing.Callable[[], T_Result],
        message: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NotificationSubType.ERRAND:
            return errand()
        if self is NotificationSubType.DECISION:
            return decision()
        if self is NotificationSubType.ATTACHMENT:
            return attachment()
        if self is NotificationSubType.STAKEHOLDER:
            return stakeholder()
        if self is NotificationSubType.PARAMETER:
            return parameter()
        if self is NotificationSubType.MESSAGE:
            return message()
        if self is NotificationSubType.SYSTEM:
            return system()
