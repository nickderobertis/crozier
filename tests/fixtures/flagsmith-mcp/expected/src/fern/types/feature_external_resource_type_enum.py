

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FeatureExternalResourceTypeEnum(enum.StrEnum):
    """
    * `GITHUB_ISSUE` - GitHub Issue
    * `GITHUB_PR` - GitHub PR
    """

    GITHUB_ISSUE = "GITHUB_ISSUE"
    GITHUB_PR = "GITHUB_PR"

    def visit(self, github_issue: typing.Callable[[], T_Result], github_pr: typing.Callable[[], T_Result]) -> T_Result:
        if self is FeatureExternalResourceTypeEnum.GITHUB_ISSUE:
            return github_issue()
        if self is FeatureExternalResourceTypeEnum.GITHUB_PR:
            return github_pr()
