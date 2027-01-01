

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RuntimeArchiveSubjectRequestSubjectKind(enum.StrEnum):
    DEAL = "deal"
    JOB = "job"

    def visit(self, deal: typing.Callable[[], T_Result], job: typing.Callable[[], T_Result]) -> T_Result:
        if self is RuntimeArchiveSubjectRequestSubjectKind.DEAL:
            return deal()
        if self is RuntimeArchiveSubjectRequestSubjectKind.JOB:
            return job()
