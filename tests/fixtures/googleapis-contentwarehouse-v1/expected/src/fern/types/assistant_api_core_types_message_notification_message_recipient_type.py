

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesMessageNotificationMessageRecipientType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    INDIVIDUAL = "INDIVIDUAL"
    GROUP = "GROUP"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        individual: typing.Callable[[], T_Result],
        group: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesMessageNotificationMessageRecipientType.UNKNOWN:
            return unknown()
        if self is AssistantApiCoreTypesMessageNotificationMessageRecipientType.INDIVIDUAL:
            return individual()
        if self is AssistantApiCoreTypesMessageNotificationMessageRecipientType.GROUP:
            return group()
