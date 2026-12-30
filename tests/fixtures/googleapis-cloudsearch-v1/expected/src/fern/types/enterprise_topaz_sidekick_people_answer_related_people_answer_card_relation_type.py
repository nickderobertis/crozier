

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardRelationType(enum.StrEnum):
    """
    Defines the type of relation the list of people have with the subject of the card.
    """

    UNKNOWN = "UNKNOWN"
    DIRECT_REPORTS = "DIRECT_REPORTS"
    MANAGER = "MANAGER"
    PEERS = "PEERS"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        direct_reports: typing.Callable[[], T_Result],
        manager: typing.Callable[[], T_Result],
        peers: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardRelationType.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardRelationType.DIRECT_REPORTS:
            return direct_reports()
        if self is EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardRelationType.MANAGER:
            return manager()
        if self is EnterpriseTopazSidekickPeopleAnswerRelatedPeopleAnswerCardRelationType.PEERS:
            return peers()
