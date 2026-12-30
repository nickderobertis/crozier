

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContentAttributionsOutgoingAttributionBestEvidenceType(enum.StrEnum):
    PAGE_LINK_TO = "PAGE_LINK_TO"
    SITE_LINK_TO = "SITE_LINK_TO"
    SITE_OTHER_PAGE_LINK_TO = "SITE_OTHER_PAGE_LINK_TO"
    ORG_OTHER_SITE_LINK_TO = "ORG_OTHER_SITE_LINK_TO"
    ORG_OTHER_PAGE_LINK_TO = "ORG_OTHER_PAGE_LINK_TO"
    SITE_SCORE_BASED = "SITE_SCORE_BASED"
    LOW_CONFIDENCE_LINK_TO = "LOW_CONFIDENCE_LINK_TO"
    ANCHOR_ATTRIBUTION_TO = "ANCHOR_ATTRIBUTION_TO"
    SITE_NAME_MENTION = "SITE_NAME_MENTION"
    SITE_NAME_MENTION_KEYWORDED = "SITE_NAME_MENTION_KEYWORDED"
    EVIDENCE_TYPE_END = "EVIDENCE_TYPE_END"

    def visit(
        self,
        page_link_to: typing.Callable[[], T_Result],
        site_link_to: typing.Callable[[], T_Result],
        site_other_page_link_to: typing.Callable[[], T_Result],
        org_other_site_link_to: typing.Callable[[], T_Result],
        org_other_page_link_to: typing.Callable[[], T_Result],
        site_score_based: typing.Callable[[], T_Result],
        low_confidence_link_to: typing.Callable[[], T_Result],
        anchor_attribution_to: typing.Callable[[], T_Result],
        site_name_mention: typing.Callable[[], T_Result],
        site_name_mention_keyworded: typing.Callable[[], T_Result],
        evidence_type_end: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContentAttributionsOutgoingAttributionBestEvidenceType.PAGE_LINK_TO:
            return page_link_to()
        if self is ContentAttributionsOutgoingAttributionBestEvidenceType.SITE_LINK_TO:
            return site_link_to()
        if self is ContentAttributionsOutgoingAttributionBestEvidenceType.SITE_OTHER_PAGE_LINK_TO:
            return site_other_page_link_to()
        if self is ContentAttributionsOutgoingAttributionBestEvidenceType.ORG_OTHER_SITE_LINK_TO:
            return org_other_site_link_to()
        if self is ContentAttributionsOutgoingAttributionBestEvidenceType.ORG_OTHER_PAGE_LINK_TO:
            return org_other_page_link_to()
        if self is ContentAttributionsOutgoingAttributionBestEvidenceType.SITE_SCORE_BASED:
            return site_score_based()
        if self is ContentAttributionsOutgoingAttributionBestEvidenceType.LOW_CONFIDENCE_LINK_TO:
            return low_confidence_link_to()
        if self is ContentAttributionsOutgoingAttributionBestEvidenceType.ANCHOR_ATTRIBUTION_TO:
            return anchor_attribution_to()
        if self is ContentAttributionsOutgoingAttributionBestEvidenceType.SITE_NAME_MENTION:
            return site_name_mention()
        if self is ContentAttributionsOutgoingAttributionBestEvidenceType.SITE_NAME_MENTION_KEYWORDED:
            return site_name_mention_keyworded()
        if self is ContentAttributionsOutgoingAttributionBestEvidenceType.EVIDENCE_TYPE_END:
            return evidence_type_end()
