

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantContextProviderSelectionResultBucketedFinalScore(enum.StrEnum):
    """
    Alternative bucketed score for use by downstream ranking providers. A raw numeric score is subject to semantic-drift, while a bucket is not.
    """

    DEFAULT_BUCKET = "DEFAULT_BUCKET"

    def visit(self, default_bucket: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssistantContextProviderSelectionResultBucketedFinalScore.DEFAULT_BUCKET:
            return default_bucket()
