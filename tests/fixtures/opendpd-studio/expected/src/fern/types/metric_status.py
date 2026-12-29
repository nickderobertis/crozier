

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetricStatus(enum.StrEnum):
    OK = "ok"
    NOT_APPLICABLE = "not_applicable"
    MISSING_REFERENCE = "missing_reference"
    INVALID = "invalid"
    FAILED = "failed"

    def visit(
        self,
        ok: typing.Callable[[], T_Result],
        not_applicable: typing.Callable[[], T_Result],
        missing_reference: typing.Callable[[], T_Result],
        invalid: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MetricStatus.OK:
            return ok()
        if self is MetricStatus.NOT_APPLICABLE:
            return not_applicable()
        if self is MetricStatus.MISSING_REFERENCE:
            return missing_reference()
        if self is MetricStatus.INVALID:
            return invalid()
        if self is MetricStatus.FAILED:
            return failed()
