

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UploadFilePurpose(enum.StrEnum):
    """
    The intended purpose of the file. Supported values are `assistants`, `assistants_output`, `batch`, `batch_output`, `fine-tune`, `fine-tune-results` and `vision`.
    """

    ASSISTANTS = "assistants"
    ASSISTANTS_OUTPUT = "assistants_output"
    BATCH = "batch"
    BATCH_OUTPUT = "batch_output"
    FINE_TUNE = "fine-tune"
    FINE_TUNE_RESULTS = "fine-tune-results"
    VISION = "vision"

    def visit(
        self,
        assistants: typing.Callable[[], T_Result],
        assistants_output: typing.Callable[[], T_Result],
        batch: typing.Callable[[], T_Result],
        batch_output: typing.Callable[[], T_Result],
        fine_tune: typing.Callable[[], T_Result],
        fine_tune_results: typing.Callable[[], T_Result],
        vision: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UploadFilePurpose.ASSISTANTS:
            return assistants()
        if self is UploadFilePurpose.ASSISTANTS_OUTPUT:
            return assistants_output()
        if self is UploadFilePurpose.BATCH:
            return batch()
        if self is UploadFilePurpose.BATCH_OUTPUT:
            return batch_output()
        if self is UploadFilePurpose.FINE_TUNE:
            return fine_tune()
        if self is UploadFilePurpose.FINE_TUNE_RESULTS:
            return fine_tune_results()
        if self is UploadFilePurpose.VISION:
            return vision()
