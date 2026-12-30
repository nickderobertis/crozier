

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImportReportDatasetStatus(enum.StrEnum):
    IMPORTED = "imported"
    EXISTING = "existing"
    REGISTERED_BUILTIN = "registered_builtin"
    MISSING = "missing"

    def visit(
        self,
        imported: typing.Callable[[], T_Result],
        existing: typing.Callable[[], T_Result],
        registered_builtin: typing.Callable[[], T_Result],
        missing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImportReportDatasetStatus.IMPORTED:
            return imported()
        if self is ImportReportDatasetStatus.EXISTING:
            return existing()
        if self is ImportReportDatasetStatus.REGISTERED_BUILTIN:
            return registered_builtin()
        if self is ImportReportDatasetStatus.MISSING:
            return missing()
