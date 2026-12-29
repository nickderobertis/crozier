

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CleanupTarget(enum.StrEnum):
    """
    Cleanup target enumeration.
    """

    FULL_DATASET = "full_dataset"
    TEMP_FILES = "temp_files"
    FAILED_JOBS = "failed_jobs"

    def visit(
        self,
        full_dataset: typing.Callable[[], T_Result],
        temp_files: typing.Callable[[], T_Result],
        failed_jobs: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CleanupTarget.FULL_DATASET:
            return full_dataset()
        if self is CleanupTarget.TEMP_FILES:
            return temp_files()
        if self is CleanupTarget.FAILED_JOBS:
            return failed_jobs()
