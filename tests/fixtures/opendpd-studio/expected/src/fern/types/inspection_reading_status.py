

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InspectionReadingStatus(enum.StrEnum):
    OK = "ok"
    INVALID = "invalid"
    NOT_APPLICABLE = "not_applicable"
    MISSING_REFERENCE = "missing_reference"
    REVIEW_REQUIRED = "review_required"

    def visit(
        self,
        ok: typing.Callable[[], T_Result],
        invalid: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
        missing_reference: typing.Callable[[], T_Result],
        review_required: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InspectionReadingStatus.OK:
            return ok()
        if self is InspectionReadingStatus.INVALID:
            return invalid()
        if self is InspectionReadingStatus.NOT_APPLICABLE:
            return not_applicable()
        if self is InspectionReadingStatus.MISSING_REFERENCE:
            return missing_reference()
        if self is InspectionReadingStatus.REVIEW_REQUIRED:
            return review_required()
