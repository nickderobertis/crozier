

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickPersonProfileCardRelatedPeopleRelation(enum.StrEnum):
    """
    Relation type.
    """

    UNKNOWN = "UNKNOWN"
    MANAGER = "MANAGER"
    DIRECT_REPORT = "DIRECT_REPORT"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        manager: typing.Callable[[], T_Result],
        direct_report: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickPersonProfileCardRelatedPeopleRelation.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickPersonProfileCardRelatedPeopleRelation.MANAGER:
            return manager()
        if self is EnterpriseTopazSidekickPersonProfileCardRelatedPeopleRelation.DIRECT_REPORT:
            return direct_report()
