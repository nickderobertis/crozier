

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskType(enum.StrEnum):
    MERGE_CONFLICTS = "MERGE_CONFLICTS"
    FAILING_CHECKS = "FAILING_CHECKS"
    UNRESOLVED_COMMENTS = "UNRESOLVED_COMMENTS"
    OPEN_ISSUE = "OPEN_ISSUE"
    OPEN_PR = "OPEN_PR"
    CREATE_MICROAGENT = "CREATE_MICROAGENT"

    def visit(
        self,
        merge_conflicts: typing.Callable[[], T_Result],
        failing_checks: typing.Callable[[], T_Result],
        unresolved_comments: typing.Callable[[], T_Result],
        open_issue: typing.Callable[[], T_Result],
        open_pr: typing.Callable[[], T_Result],
        create_microagent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TaskType.MERGE_CONFLICTS:
            return merge_conflicts()
        if self is TaskType.FAILING_CHECKS:
            return failing_checks()
        if self is TaskType.UNRESOLVED_COMMENTS:
            return unresolved_comments()
        if self is TaskType.OPEN_ISSUE:
            return open_issue()
        if self is TaskType.OPEN_PR:
            return open_pr()
        if self is TaskType.CREATE_MICROAGENT:
            return create_microagent()
