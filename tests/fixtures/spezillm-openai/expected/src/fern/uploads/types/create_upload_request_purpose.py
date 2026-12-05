

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateUploadRequestPurpose(enum.StrEnum):
    """
    The intended purpose of the uploaded file.

    See the [documentation on File purposes](/docs/api-reference/files/create#files-create-purpose).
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
        if self is CreateUploadRequestPurpose.ASSISTANTS:
            return assistants()
        if self is CreateUploadRequestPurpose.BATCH:
            return batch()
        if self is CreateUploadRequestPurpose.FINE_TUNE:
            return fine_tune()
        if self is CreateUploadRequestPurpose.VISION:
            return vision()
