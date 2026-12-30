

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutProjectsProjectidPagesPagenameReportbadRequestReason(enum.StrEnum):
    MISSING_IMAGE = "missing_image"
    MISSING_TEXT = "missing_text"
    IMAGE_TEXT_MISMATCH = "image_text_mismatch"
    CORRUPTED_IMAGE = "corrupted_image"
    OTHER = "other"

    def visit(
        self,
        missing_image: typing.Callable[[], T_Result],
        missing_text: typing.Callable[[], T_Result],
        image_text_mismatch: typing.Callable[[], T_Result],
        corrupted_image: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutProjectsProjectidPagesPagenameReportbadRequestReason.MISSING_IMAGE:
            return missing_image()
        if self is PutProjectsProjectidPagesPagenameReportbadRequestReason.MISSING_TEXT:
            return missing_text()
        if self is PutProjectsProjectidPagesPagenameReportbadRequestReason.IMAGE_TEXT_MISMATCH:
            return image_text_mismatch()
        if self is PutProjectsProjectidPagesPagenameReportbadRequestReason.CORRUPTED_IMAGE:
            return corrupted_image()
        if self is PutProjectsProjectidPagesPagenameReportbadRequestReason.OTHER:
            return other()
