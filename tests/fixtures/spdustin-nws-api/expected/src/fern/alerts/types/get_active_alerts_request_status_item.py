

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetActiveAlertsRequestStatusItem(enum.StrEnum):
    ACTUAL = "actual"
    EXERCISE = "exercise"
    SYSTEM = "system"
    TEST = "test"
    DRAFT = "draft"

    def visit(
        self,
        actual: typing.Callable[[], T_Result],
        exercise: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
        test: typing.Callable[[], T_Result],
        draft: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetActiveAlertsRequestStatusItem.ACTUAL:
            return actual()
        if self is GetActiveAlertsRequestStatusItem.EXERCISE:
            return exercise()
        if self is GetActiveAlertsRequestStatusItem.SYSTEM:
            return system()
        if self is GetActiveAlertsRequestStatusItem.TEST:
            return test()
        if self is GetActiveAlertsRequestStatusItem.DRAFT:
            return draft()
