

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SignalBindingUpdateRequestUnmatchedSenderPolicy(enum.StrEnum):
    MANUAL_REVIEW = "manual_review"
    CREATE_STANDALONE = "create_standalone"

    def visit(
        self, manual_review: typing.Callable[[], T_Result], create_standalone: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is SignalBindingUpdateRequestUnmatchedSenderPolicy.MANUAL_REVIEW:
            return manual_review()
        if self is SignalBindingUpdateRequestUnmatchedSenderPolicy.CREATE_STANDALONE:
            return create_standalone()
