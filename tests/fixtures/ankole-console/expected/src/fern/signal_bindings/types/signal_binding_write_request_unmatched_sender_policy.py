

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SignalBindingWriteRequestUnmatchedSenderPolicy(enum.StrEnum):
    MANUAL_REVIEW = "manual_review"
    CREATE_STANDALONE = "create_standalone"

    def visit(
        self, manual_review: typing.Callable[[], T_Result], create_standalone: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is SignalBindingWriteRequestUnmatchedSenderPolicy.MANUAL_REVIEW:
            return manual_review()
        if self is SignalBindingWriteRequestUnmatchedSenderPolicy.CREATE_STANDALONE:
            return create_standalone()
