

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FileUploadInfoUnknownStatusStatus(enum.StrEnum):
    """
    The system does not have information about the task.

    Note: Uploadcare stores information about the `/from_url/` tasks for a limited
    period of time only. The endpoint can return the status `unknown` for the tasks
    that are tool old (or that have not been created at all).
    """

    UNKNOWN = "unknown"

    def visit(self, unknown: typing.Callable[[], T_Result]) -> T_Result:
        if self is FileUploadInfoUnknownStatusStatus.UNKNOWN:
            return unknown()
