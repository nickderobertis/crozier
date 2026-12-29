

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Recommendation(enum.StrEnum):
    ACCEPTED = "Accepted"
    REJECTED = "Rejected"
    ACCEPTED_WITH_REVISION = "Accepted with Revision"

    def visit(
        self,
        accepted: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        accepted_with_revision: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Recommendation.ACCEPTED:
            return accepted()
        if self is Recommendation.REJECTED:
            return rejected()
        if self is Recommendation.ACCEPTED_WITH_REVISION:
            return accepted_with_revision()
