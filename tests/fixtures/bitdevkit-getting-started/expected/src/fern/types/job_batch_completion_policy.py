

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JobBatchCompletionPolicy(enum.StrEnum):
    REQUIRE_ALL_SUCCEEDED = "RequireAllSucceeded"
    ALLOW_PARTIAL_COMPLETION = "AllowPartialCompletion"

    def visit(
        self,
        require_all_succeeded: typing.Callable[[], T_Result],
        allow_partial_completion: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is JobBatchCompletionPolicy.REQUIRE_ALL_SUCCEEDED:
            return require_all_succeeded()
        if self is JobBatchCompletionPolicy.ALLOW_PARTIAL_COMPLETION:
            return allow_partial_completion()
