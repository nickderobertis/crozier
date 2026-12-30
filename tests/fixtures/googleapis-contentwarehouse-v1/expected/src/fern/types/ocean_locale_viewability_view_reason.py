

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OceanLocaleViewabilityViewReason(enum.StrEnum):
    """
    The reason for the view_type.
    """

    REASON_UNKNOWN = "REASON_UNKNOWN"
    REASON_NO_SOURCE = "REASON_NO_SOURCE"
    REASON_KILLED = "REASON_KILLED"
    REASON_CONTENT_TYPE = "REASON_CONTENT_TYPE"
    REASON_SCANLESS = "REASON_SCANLESS"
    REASON_OPTED_OUT = "REASON_OPTED_OUT"
    REASON_QUALITY = "REASON_QUALITY"
    REASON_INSUFFICIENT_PAGES = "REASON_INSUFFICIENT_PAGES"
    REASON_PARTNER = "REASON_PARTNER"
    REASON_REFERENCE = "REASON_REFERENCE"
    REASON_COPYRIGHT = "REASON_COPYRIGHT"
    REASON_PUBLIC_DOMAIN = "REASON_PUBLIC_DOMAIN"
    REASON_NEW_COURTESY = "REASON_NEW_COURTESY"
    REASON_LIBRARY_RESTRICT = "REASON_LIBRARY_RESTRICT"
    REASON_INDEXING_OVERRIDE = "REASON_INDEXING_OVERRIDE"
    REASON_UPLIFTED = "REASON_UPLIFTED"
    REASON_OUTSTANDING_QUESTIONS = "REASON_OUTSTANDING_QUESTIONS"
    REASON_NO_VALID_SCANJOBS = "REASON_NO_VALID_SCANJOBS"
    REASON_OPEN_ACCESS_DEPRECATED = "REASON_OPEN_ACCESS_DEPRECATED"

    def visit(
        self,
        reason_unknown: typing.Callable[[], T_Result],
        reason_no_source: typing.Callable[[], T_Result],
        reason_killed: typing.Callable[[], T_Result],
        reason_content_type: typing.Callable[[], T_Result],
        reason_scanless: typing.Callable[[], T_Result],
        reason_opted_out: typing.Callable[[], T_Result],
        reason_quality: typing.Callable[[], T_Result],
        reason_insufficient_pages: typing.Callable[[], T_Result],
        reason_partner: typing.Callable[[], T_Result],
        reason_reference: typing.Callable[[], T_Result],
        reason_copyright: typing.Callable[[], T_Result],
        reason_public_domain: typing.Callable[[], T_Result],
        reason_new_courtesy: typing.Callable[[], T_Result],
        reason_library_restrict: typing.Callable[[], T_Result],
        reason_indexing_override: typing.Callable[[], T_Result],
        reason_uplifted: typing.Callable[[], T_Result],
        reason_outstanding_questions: typing.Callable[[], T_Result],
        reason_no_valid_scanjobs: typing.Callable[[], T_Result],
        reason_open_access_deprecated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OceanLocaleViewabilityViewReason.REASON_UNKNOWN:
            return reason_unknown()
        if self is OceanLocaleViewabilityViewReason.REASON_NO_SOURCE:
            return reason_no_source()
        if self is OceanLocaleViewabilityViewReason.REASON_KILLED:
            return reason_killed()
        if self is OceanLocaleViewabilityViewReason.REASON_CONTENT_TYPE:
            return reason_content_type()
        if self is OceanLocaleViewabilityViewReason.REASON_SCANLESS:
            return reason_scanless()
        if self is OceanLocaleViewabilityViewReason.REASON_OPTED_OUT:
            return reason_opted_out()
        if self is OceanLocaleViewabilityViewReason.REASON_QUALITY:
            return reason_quality()
        if self is OceanLocaleViewabilityViewReason.REASON_INSUFFICIENT_PAGES:
            return reason_insufficient_pages()
        if self is OceanLocaleViewabilityViewReason.REASON_PARTNER:
            return reason_partner()
        if self is OceanLocaleViewabilityViewReason.REASON_REFERENCE:
            return reason_reference()
        if self is OceanLocaleViewabilityViewReason.REASON_COPYRIGHT:
            return reason_copyright()
        if self is OceanLocaleViewabilityViewReason.REASON_PUBLIC_DOMAIN:
            return reason_public_domain()
        if self is OceanLocaleViewabilityViewReason.REASON_NEW_COURTESY:
            return reason_new_courtesy()
        if self is OceanLocaleViewabilityViewReason.REASON_LIBRARY_RESTRICT:
            return reason_library_restrict()
        if self is OceanLocaleViewabilityViewReason.REASON_INDEXING_OVERRIDE:
            return reason_indexing_override()
        if self is OceanLocaleViewabilityViewReason.REASON_UPLIFTED:
            return reason_uplifted()
        if self is OceanLocaleViewabilityViewReason.REASON_OUTSTANDING_QUESTIONS:
            return reason_outstanding_questions()
        if self is OceanLocaleViewabilityViewReason.REASON_NO_VALID_SCANJOBS:
            return reason_no_valid_scanjobs()
        if self is OceanLocaleViewabilityViewReason.REASON_OPEN_ACCESS_DEPRECATED:
            return reason_open_access_deprecated()
