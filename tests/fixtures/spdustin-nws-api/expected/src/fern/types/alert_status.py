

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertStatus(enum.StrEnum):
    ACTUAL = "Actual"
    EXERCISE = "Exercise"
    SYSTEM = "System"
    TEST = "Test"
    DRAFT = "Draft"

    def visit(
        self,
        actual: typing.Callable[[], T_Result],
        exercise: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
        test: typing.Callable[[], T_Result],
        draft: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlertStatus.ACTUAL:
            return actual()
        if self is AlertStatus.EXERCISE:
            return exercise()
        if self is AlertStatus.SYSTEM:
            return system()
        if self is AlertStatus.TEST:
            return test()
        if self is AlertStatus.DRAFT:
            return draft()
