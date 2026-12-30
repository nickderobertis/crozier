

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsRecurrenceFrequency(enum.StrEnum):
    """
    Required. The high-level frequency of the recurrence.
    """

    DAILY = "DAILY"
    WEEKLY = "WEEKLY"
    MONTHLY = "MONTHLY"
    YEARLY = "YEARLY"
    UNKNOWN = "UNKNOWN"

    def visit(
        self,
        daily: typing.Callable[[], T_Result],
        weekly: typing.Callable[[], T_Result],
        monthly: typing.Callable[[], T_Result],
        yearly: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsRecurrenceFrequency.DAILY:
            return daily()
        if self is NlpSemanticParsingModelsRecurrenceFrequency.WEEKLY:
            return weekly()
        if self is NlpSemanticParsingModelsRecurrenceFrequency.MONTHLY:
            return monthly()
        if self is NlpSemanticParsingModelsRecurrenceFrequency.YEARLY:
            return yearly()
        if self is NlpSemanticParsingModelsRecurrenceFrequency.UNKNOWN:
            return unknown()
