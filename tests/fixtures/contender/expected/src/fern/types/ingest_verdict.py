

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IngestVerdict(enum.StrEnum):
    """
    The Judge's advisory recommendation per proposal (OpenAI adjudication — PR-E E2). Advisory
    ONLY: it never gates apply nor widens the bulk gate. An omitted/unknown proposalId, or a Judge
    outage, maps to `needs_review`.
    """

    INCLUDE = "include"
    EXCLUDE = "exclude"
    NEEDS_REVIEW = "needs-review"

    def visit(
        self,
        include: typing.Callable[[], T_Result],
        exclude: typing.Callable[[], T_Result],
        needs_review: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IngestVerdict.INCLUDE:
            return include()
        if self is IngestVerdict.EXCLUDE:
            return exclude()
        if self is IngestVerdict.NEEDS_REVIEW:
            return needs_review()
