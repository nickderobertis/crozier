

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AccountIndustry(enum.StrEnum):
    """
    ~
    """

    UNKNOWN = "UNKNOWN"
    ADVERTISING = "ADVERTISING"
    AUTOMOTIVE = "AUTOMOTIVE"
    COLLECTIONS = "COLLECTIONS"
    CONSULTING = "CONSULTING"
    DECLINE = "DECLINE"
    EDUCATION = "EDUCATION"
    EMERGENCY = "EMERGENCY"
    ENTERTAINMENT = "ENTERTAINMENT"
    FINANCE = "FINANCE"
    HOSPITALITY = "HOSPITALITY"
    HEALTHFITNESS = "HEALTHFITNESS"
    HEALTHCARE = "HEALTHCARE"
    INSURANCE = "INSURANCE"
    LEAD = "LEAD"
    OTHER = "OTHER"
    POLITICAL = "POLITICAL"
    REAL_ESTATE = "REAL_ESTATE"
    RETAIL = "RETAIL"
    SEARCH_MARKETING = "SEARCH_MARKETING"
    TELECOM = "TELECOM"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        advertising: typing.Callable[[], T_Result],
        automotive: typing.Callable[[], T_Result],
        collections: typing.Callable[[], T_Result],
        consulting: typing.Callable[[], T_Result],
        decline: typing.Callable[[], T_Result],
        education: typing.Callable[[], T_Result],
        emergency: typing.Callable[[], T_Result],
        entertainment: typing.Callable[[], T_Result],
        finance: typing.Callable[[], T_Result],
        hospitality: typing.Callable[[], T_Result],
        healthfitness: typing.Callable[[], T_Result],
        healthcare: typing.Callable[[], T_Result],
        insurance: typing.Callable[[], T_Result],
        lead: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
        political: typing.Callable[[], T_Result],
        real_estate: typing.Callable[[], T_Result],
        retail: typing.Callable[[], T_Result],
        search_marketing: typing.Callable[[], T_Result],
        telecom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AccountIndustry.UNKNOWN:
            return unknown()
        if self is AccountIndustry.ADVERTISING:
            return advertising()
        if self is AccountIndustry.AUTOMOTIVE:
            return automotive()
        if self is AccountIndustry.COLLECTIONS:
            return collections()
        if self is AccountIndustry.CONSULTING:
            return consulting()
        if self is AccountIndustry.DECLINE:
            return decline()
        if self is AccountIndustry.EDUCATION:
            return education()
        if self is AccountIndustry.EMERGENCY:
            return emergency()
        if self is AccountIndustry.ENTERTAINMENT:
            return entertainment()
        if self is AccountIndustry.FINANCE:
            return finance()
        if self is AccountIndustry.HOSPITALITY:
            return hospitality()
        if self is AccountIndustry.HEALTHFITNESS:
            return healthfitness()
        if self is AccountIndustry.HEALTHCARE:
            return healthcare()
        if self is AccountIndustry.INSURANCE:
            return insurance()
        if self is AccountIndustry.LEAD:
            return lead()
        if self is AccountIndustry.OTHER:
            return other()
        if self is AccountIndustry.POLITICAL:
            return political()
        if self is AccountIndustry.REAL_ESTATE:
            return real_estate()
        if self is AccountIndustry.RETAIL:
            return retail()
        if self is AccountIndustry.SEARCH_MARKETING:
            return search_marketing()
        if self is AccountIndustry.TELECOM:
            return telecom()
