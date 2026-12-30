

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityActionsReminderLocationLocationType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    HOME = "HOME"
    WORK = "WORK"
    CHAIN = "CHAIN"
    CATEGORICAL = "CATEGORICAL"
    CUSTOM = "CUSTOM"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        home: typing.Callable[[], T_Result],
        work: typing.Callable[[], T_Result],
        chain: typing.Callable[[], T_Result],
        categorical: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityActionsReminderLocationLocationType.UNKNOWN:
            return unknown()
        if self is QualityActionsReminderLocationLocationType.HOME:
            return home()
        if self is QualityActionsReminderLocationLocationType.WORK:
            return work()
        if self is QualityActionsReminderLocationLocationType.CHAIN:
            return chain()
        if self is QualityActionsReminderLocationLocationType.CATEGORICAL:
            return categorical()
        if self is QualityActionsReminderLocationLocationType.CUSTOM:
            return custom()
