

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardResponseStatus(enum.StrEnum):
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
        if self is EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardResponseStatus.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardResponseStatus.SUCCESS:
            return success()
        if self is EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardResponseStatus.MISSING_PERSON:
            return missing_person()
        if self is EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardResponseStatus.MISSING_DATA:
            return missing_data()
