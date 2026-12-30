

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamManualReviewerInfoCredentialItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    LEGAL = "LEGAL"
    POLICY = "POLICY"
    ANALYST = "ANALYST"
    LEGAL_PANEL = "LEGAL_PANEL"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        legal: typing.Callable[[], T_Result],
        policy: typing.Callable[[], T_Result],
        analyst: typing.Callable[[], T_Result],
        legal_panel: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AbuseiamManualReviewerInfoCredentialItem.UNKNOWN:
            return unknown()
        if self is AbuseiamManualReviewerInfoCredentialItem.LEGAL:
            return legal()
        if self is AbuseiamManualReviewerInfoCredentialItem.POLICY:
            return policy()
        if self is AbuseiamManualReviewerInfoCredentialItem.ANALYST:
            return analyst()
        if self is AbuseiamManualReviewerInfoCredentialItem.LEGAL_PANEL:
            return legal_panel()
