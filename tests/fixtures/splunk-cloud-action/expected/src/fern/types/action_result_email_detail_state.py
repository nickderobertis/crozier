

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionResultEmailDetailState(enum.StrEnum):
    PENDING = "PENDING"
    NOT_FOUND = "NOT_FOUND"
    SUCCEEDED = "SUCCEEDED"
    BOUNCED = "BOUNCED"
    RECIPIENT_COMPLAINED = "RECIPIENT_COMPLAINED"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        bounced: typing.Callable[[], T_Result],
        recipient_complained: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActionResultEmailDetailState.PENDING:
            return pending()
        if self is ActionResultEmailDetailState.NOT_FOUND:
            return not_found()
        if self is ActionResultEmailDetailState.SUCCEEDED:
            return succeeded()
        if self is ActionResultEmailDetailState.BOUNCED:
            return bounced()
        if self is ActionResultEmailDetailState.RECIPIENT_COMPLAINED:
            return recipient_complained()
