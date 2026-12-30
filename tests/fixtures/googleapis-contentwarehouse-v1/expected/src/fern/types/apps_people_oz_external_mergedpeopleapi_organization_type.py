

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiOrganizationType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    WORK = "WORK"
    SCHOOL = "SCHOOL"
    DOMAIN_ONLY = "DOMAIN_ONLY"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        work: typing.Callable[[], T_Result],
        school: typing.Callable[[], T_Result],
        domain_only: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiOrganizationType.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiOrganizationType.WORK:
            return work()
        if self is AppsPeopleOzExternalMergedpeopleapiOrganizationType.SCHOOL:
            return school()
        if self is AppsPeopleOzExternalMergedpeopleapiOrganizationType.DOMAIN_ONLY:
            return domain_only()
