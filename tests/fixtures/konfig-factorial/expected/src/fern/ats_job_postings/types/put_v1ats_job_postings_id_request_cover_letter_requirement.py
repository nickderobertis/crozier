

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1AtsJobPostingsIdRequestCoverLetterRequirement(enum.StrEnum):
    MANDATORY = "mandatory"
    OPTIONAL = "optional"
    DO_NOT_ASK = "do_not_ask"

    def visit(
        self,
        mandatory: typing.Callable[[], T_Result],
        optional: typing.Callable[[], T_Result],
        do_not_ask: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutV1AtsJobPostingsIdRequestCoverLetterRequirement.MANDATORY:
            return mandatory()
        if self is PutV1AtsJobPostingsIdRequestCoverLetterRequirement.OPTIONAL:
            return optional()
        if self is PutV1AtsJobPostingsIdRequestCoverLetterRequirement.DO_NOT_ASK:
            return do_not_ask()
