

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1AtsJobPostingsIdRequestPhotoRequirement(enum.StrEnum):
    MANDATORY = "mandatory"
    OPTIONAL = "optional"
    DO_NOT_ASK = "do_not_ask"

    def visit(
        self,
        mandatory: typing.Callable[[], T_Result],
        optional: typing.Callable[[], T_Result],
        do_not_ask: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutV1AtsJobPostingsIdRequestPhotoRequirement.MANDATORY:
            return mandatory()
        if self is PutV1AtsJobPostingsIdRequestPhotoRequirement.OPTIONAL:
            return optional()
        if self is PutV1AtsJobPostingsIdRequestPhotoRequirement.DO_NOT_ASK:
            return do_not_ask()
