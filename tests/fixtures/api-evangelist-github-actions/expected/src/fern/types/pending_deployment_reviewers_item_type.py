

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PendingDeploymentReviewersItemType(enum.StrEnum):
    USER = "User"
    TEAM = "Team"

    def visit(self, user: typing.Callable[[], T_Result], team: typing.Callable[[], T_Result]) -> T_Result:
        if self is PendingDeploymentReviewersItemType.USER:
            return user()
        if self is PendingDeploymentReviewersItemType.TEAM:
            return team()
