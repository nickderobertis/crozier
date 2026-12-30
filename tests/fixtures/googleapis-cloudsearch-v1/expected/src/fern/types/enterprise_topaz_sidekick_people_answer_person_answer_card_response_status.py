

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickPeopleAnswerPersonAnswerCardResponseStatus(enum.StrEnum):
    """
    The response status.
    """

    UNKNOWN = "UNKNOWN"
    SUCCESS = "SUCCESS"
    MISSING_PERSON = "MISSING_PERSON"
    MISSING_DATA = "MISSING_DATA"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        success: typing.Callable[[], T_Result],
        missing_person: typing.Callable[[], T_Result],
        missing_data: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickPeopleAnswerPersonAnswerCardResponseStatus.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickPeopleAnswerPersonAnswerCardResponseStatus.SUCCESS:
            return success()
        if self is EnterpriseTopazSidekickPeopleAnswerPersonAnswerCardResponseStatus.MISSING_PERSON:
            return missing_person()
        if self is EnterpriseTopazSidekickPeopleAnswerPersonAnswerCardResponseStatus.MISSING_DATA:
            return missing_data()
