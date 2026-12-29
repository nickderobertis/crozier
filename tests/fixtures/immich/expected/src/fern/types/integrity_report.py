

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IntegrityReport(enum.StrEnum):
    """
    Integrity report type
    """

    UNTRACKED_FILE = "untracked_file"
    MISSING_FILE = "missing_file"
    CHECKSUM_MISMATCH = "checksum_mismatch"

    def visit(
        self,
        untracked_file: typing.Callable[[], T_Result],
        missing_file: typing.Callable[[], T_Result],
        checksum_mismatch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IntegrityReport.UNTRACKED_FILE:
            return untracked_file()
        if self is IntegrityReport.MISSING_FILE:
            return missing_file()
        if self is IntegrityReport.CHECKSUM_MISMATCH:
            return checksum_mismatch()
