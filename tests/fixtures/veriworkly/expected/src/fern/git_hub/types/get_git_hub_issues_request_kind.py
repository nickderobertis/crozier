

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetGitHubIssuesRequestKind(enum.StrEnum):
    ISSUE = "issue"
    PULL_REQUEST = "pull-request"
    ALL = "all"

    def visit(
        self,
        issue: typing.Callable[[], T_Result],
        pull_request: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetGitHubIssuesRequestKind.ISSUE:
            return issue()
        if self is GetGitHubIssuesRequestKind.PULL_REQUEST:
            return pull_request()
        if self is GetGitHubIssuesRequestKind.ALL:
            return all_()
