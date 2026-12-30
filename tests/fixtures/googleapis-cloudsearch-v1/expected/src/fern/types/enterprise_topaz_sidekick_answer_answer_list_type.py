

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickAnswerAnswerListType(enum.StrEnum):
    """
    Answer type.
    """

    UNKNOWN = "UNKNOWN"
    PERSON_ADDRESS = "PERSON_ADDRESS"
    PERSON_BIRTHDAY = "PERSON_BIRTHDAY"
    PERSON_DEPARTMENT = "PERSON_DEPARTMENT"
    PERSON_DESK_LOCATION = "PERSON_DESK_LOCATION"
    PERSON_EMAIL = "PERSON_EMAIL"
    PERSON_JOB_TITLE = "PERSON_JOB_TITLE"
    PERSON_PHONE = "PERSON_PHONE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        person_address: typing.Callable[[], T_Result],
        person_birthday: typing.Callable[[], T_Result],
        person_department: typing.Callable[[], T_Result],
        person_desk_location: typing.Callable[[], T_Result],
        person_email: typing.Callable[[], T_Result],
        person_job_title: typing.Callable[[], T_Result],
        person_phone: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickAnswerAnswerListType.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickAnswerAnswerListType.PERSON_ADDRESS:
            return person_address()
        if self is EnterpriseTopazSidekickAnswerAnswerListType.PERSON_BIRTHDAY:
            return person_birthday()
        if self is EnterpriseTopazSidekickAnswerAnswerListType.PERSON_DEPARTMENT:
            return person_department()
        if self is EnterpriseTopazSidekickAnswerAnswerListType.PERSON_DESK_LOCATION:
            return person_desk_location()
        if self is EnterpriseTopazSidekickAnswerAnswerListType.PERSON_EMAIL:
            return person_email()
        if self is EnterpriseTopazSidekickAnswerAnswerListType.PERSON_JOB_TITLE:
            return person_job_title()
        if self is EnterpriseTopazSidekickAnswerAnswerListType.PERSON_PHONE:
            return person_phone()
