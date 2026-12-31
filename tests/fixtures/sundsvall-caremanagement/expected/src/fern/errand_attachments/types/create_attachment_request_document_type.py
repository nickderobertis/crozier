

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateAttachmentRequestDocumentType(enum.StrEnum):
    ERRAND = "ERRAND"
    CASE_DATA = "CASE_DATA"
    DECISION = "DECISION"

    def visit(
        self,
        errand: typing.Callable[[], T_Result],
        case_data: typing.Callable[[], T_Result],
        decision: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateAttachmentRequestDocumentType.ERRAND:
            return errand()
        if self is CreateAttachmentRequestDocumentType.CASE_DATA:
            return case_data()
        if self is CreateAttachmentRequestDocumentType.DECISION:
            return decision()
