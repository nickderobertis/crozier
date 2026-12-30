

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CheckEventType(enum.StrEnum):
    CHECK_STARTED = "check.started"
    CHECK_ITEM_STARTED = "check.item_started"
    CHECK_ITEM_PASSED = "check.item_passed"
    CHECK_ITEM_FAILED = "check.item_failed"
    CHECK_PROGRESS = "check.progress"
    CHECK_COMPLETED = "check.completed"
    CHECK_CANCELLED = "check.cancelled"

    def visit(
        self,
        check_started: typing.Callable[[], T_Result],
        check_item_started: typing.Callable[[], T_Result],
        check_item_passed: typing.Callable[[], T_Result],
        check_item_failed: typing.Callable[[], T_Result],
        check_progress: typing.Callable[[], T_Result],
        check_completed: typing.Callable[[], T_Result],
        check_cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CheckEventType.CHECK_STARTED:
            return check_started()
        if self is CheckEventType.CHECK_ITEM_STARTED:
            return check_item_started()
        if self is CheckEventType.CHECK_ITEM_PASSED:
            return check_item_passed()
        if self is CheckEventType.CHECK_ITEM_FAILED:
            return check_item_failed()
        if self is CheckEventType.CHECK_PROGRESS:
            return check_progress()
        if self is CheckEventType.CHECK_COMPLETED:
            return check_completed()
        if self is CheckEventType.CHECK_CANCELLED:
            return check_cancelled()
