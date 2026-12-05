

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateFileRequestPurpose(enum.StrEnum):
    """
    The intended purpose of the uploaded file.

    Use "assistants" for [Assistants](/docs/api-reference/assistants) and [Message](/docs/api-reference/messages) files, "vision" for Assistants image file inputs, "batch" for [Batch API](/docs/guides/batch), and "fine-tune" for [Fine-tuning](/docs/api-reference/fine-tuning).
    """

    ASSISTANTS = "assistants"
    BATCH = "batch"
    FINE_TUNE = "fine-tune"
    VISION = "vision"

    def visit(
        self,
        assistants: typing.Callable[[], T_Result],
        batch: typing.Callable[[], T_Result],
        fine_tune: typing.Callable[[], T_Result],
        vision: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateFileRequestPurpose.ASSISTANTS:
            return assistants()
        if self is CreateFileRequestPurpose.BATCH:
            return batch()
        if self is CreateFileRequestPurpose.FINE_TUNE:
            return fine_tune()
        if self is CreateFileRequestPurpose.VISION:
            return vision()
