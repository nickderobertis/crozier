

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateBatchRequestEndpoint(enum.StrEnum):
    """
    The endpoint to be used for all requests in the batch. Currently `/v1/chat/completions`, `/v1/embeddings`, and `/v1/completions` are supported. Note that `/v1/embeddings` batches are also restricted to a maximum of 50,000 embedding inputs across all requests in the batch.
    """

    V1CHAT_COMPLETIONS = "/v1/chat/completions"
    V1EMBEDDINGS = "/v1/embeddings"
    V1COMPLETIONS = "/v1/completions"

    def visit(
        self,
        v1chat_completions: typing.Callable[[], T_Result],
        v1embeddings: typing.Callable[[], T_Result],
        v1completions: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateBatchRequestEndpoint.V1CHAT_COMPLETIONS:
            return v1chat_completions()
        if self is CreateBatchRequestEndpoint.V1EMBEDDINGS:
            return v1embeddings()
        if self is CreateBatchRequestEndpoint.V1COMPLETIONS:
            return v1completions()
