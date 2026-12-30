

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StorageGraphBfgTripleProvenanceRestrictionsItem(enum.StrEnum):
    REQUIRES_CITATION = "REQUIRES_CITATION"
    REQUIRES_PCOUNSEL_REVIEW = "REQUIRES_PCOUNSEL_REVIEW"
    REQUIRES_ACCESS_CONTROL = "REQUIRES_ACCESS_CONTROL"
    UNRESTRICTED_WITHIN_GOOGLE_NO3P_USE = "UNRESTRICTED_WITHIN_GOOGLE_NO_3P_USE"

    def visit(
        self,
        requires_citation: typing.Callable[[], T_Result],
        requires_pcounsel_review: typing.Callable[[], T_Result],
        requires_access_control: typing.Callable[[], T_Result],
        unrestricted_within_google_no3p_use: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StorageGraphBfgTripleProvenanceRestrictionsItem.REQUIRES_CITATION:
            return requires_citation()
        if self is StorageGraphBfgTripleProvenanceRestrictionsItem.REQUIRES_PCOUNSEL_REVIEW:
            return requires_pcounsel_review()
        if self is StorageGraphBfgTripleProvenanceRestrictionsItem.REQUIRES_ACCESS_CONTROL:
            return requires_access_control()
        if self is StorageGraphBfgTripleProvenanceRestrictionsItem.UNRESTRICTED_WITHIN_GOOGLE_NO3P_USE:
            return unrestricted_within_google_no3p_use()
