

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GitHubItemKind(enum.StrEnum):
    ISSUE = "issue"
    PULL_REQUEST = "pull-request"

    def visit(self, issue: typing.Callable[[], T_Result], pull_request: typing.Callable[[], T_Result]) -> T_Result:
        if self is GitHubItemKind.ISSUE:
            return issue()
        if self is GitHubItemKind.PULL_REQUEST:
            return pull_request()
