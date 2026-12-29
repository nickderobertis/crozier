

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamVideoReviewerType(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    CRT = "CRT"
    TIERED_CRT = "TIERED_CRT"
    POLICY = "POLICY"
    ANALYSTS = "ANALYSTS"
    LEGAL = "LEGAL"
    LEGAL_CSAI = "LEGAL_CSAI"
    LEGAL_REMOVALS = "LEGAL_REMOVALS"
    HIJACKING_TEAM = "HIJACKING_TEAM"
    CRT_CSAI = "CRT_CSAI"
    LEGAL_CSAI_LOW_PRIORITY = "LEGAL_CSAI_LOW_PRIORITY"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        crt: typing.Callable[[], T_Result],
        tiered_crt: typing.Callable[[], T_Result],
        policy: typing.Callable[[], T_Result],
        analysts: typing.Callable[[], T_Result],
        legal: typing.Callable[[], T_Result],
        legal_csai: typing.Callable[[], T_Result],
        legal_removals: typing.Callable[[], T_Result],
        hijacking_team: typing.Callable[[], T_Result],
        crt_csai: typing.Callable[[], T_Result],
        legal_csai_low_priority: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AbuseiamVideoReviewerType.UNKNOWN:
            return unknown()
        if self is AbuseiamVideoReviewerType.CRT:
            return crt()
        if self is AbuseiamVideoReviewerType.TIERED_CRT:
            return tiered_crt()
        if self is AbuseiamVideoReviewerType.POLICY:
            return policy()
        if self is AbuseiamVideoReviewerType.ANALYSTS:
            return analysts()
        if self is AbuseiamVideoReviewerType.LEGAL:
            return legal()
        if self is AbuseiamVideoReviewerType.LEGAL_CSAI:
            return legal_csai()
        if self is AbuseiamVideoReviewerType.LEGAL_REMOVALS:
            return legal_removals()
        if self is AbuseiamVideoReviewerType.HIJACKING_TEAM:
            return hijacking_team()
        if self is AbuseiamVideoReviewerType.CRT_CSAI:
            return crt_csai()
        if self is AbuseiamVideoReviewerType.LEGAL_CSAI_LOW_PRIORITY:
            return legal_csai_low_priority()
