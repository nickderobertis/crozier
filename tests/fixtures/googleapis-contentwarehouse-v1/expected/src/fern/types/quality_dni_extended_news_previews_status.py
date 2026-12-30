

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityDniExtendedNewsPreviewsStatus(enum.StrEnum):
    """
    ENP status.
    """

    STATUS_UNSPECIFIED = "STATUS_UNSPECIFIED"
    GOOGLE_DEFAULT = "GOOGLE_DEFAULT"
    DEPRECATED_DO_NOT_USE_SHOW_SNIPPET5 = "DEPRECATED_DO_NOT_USE_SHOW_SNIPPET_5"
    ENP_REJECTED = "ENP_REJECTED"
    DEPRECATED_DO_NOT_USE_DESNIPPET6 = "DEPRECATED_DO_NOT_USE_DESNIPPET_6"
    INELIGIBLE_DOMAIN = "INELIGIBLE_DOMAIN"
    QA_DESNIPPET = "QA_DESNIPPET"
    SHOW_SNIPPET = "SHOW_SNIPPET"
    DESNIPPET = "DESNIPPET"

    def visit(
        self,
        status_unspecified: typing.Callable[[], T_Result],
        google_default: typing.Callable[[], T_Result],
        deprecated_do_not_use_show_snippet5: typing.Callable[[], T_Result],
        enp_rejected: typing.Callable[[], T_Result],
        deprecated_do_not_use_desnippet6: typing.Callable[[], T_Result],
        ineligible_domain: typing.Callable[[], T_Result],
        qa_desnippet: typing.Callable[[], T_Result],
        show_snippet: typing.Callable[[], T_Result],
        desnippet: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityDniExtendedNewsPreviewsStatus.STATUS_UNSPECIFIED:
            return status_unspecified()
        if self is QualityDniExtendedNewsPreviewsStatus.GOOGLE_DEFAULT:
            return google_default()
        if self is QualityDniExtendedNewsPreviewsStatus.DEPRECATED_DO_NOT_USE_SHOW_SNIPPET5:
            return deprecated_do_not_use_show_snippet5()
        if self is QualityDniExtendedNewsPreviewsStatus.ENP_REJECTED:
            return enp_rejected()
        if self is QualityDniExtendedNewsPreviewsStatus.DEPRECATED_DO_NOT_USE_DESNIPPET6:
            return deprecated_do_not_use_desnippet6()
        if self is QualityDniExtendedNewsPreviewsStatus.INELIGIBLE_DOMAIN:
            return ineligible_domain()
        if self is QualityDniExtendedNewsPreviewsStatus.QA_DESNIPPET:
            return qa_desnippet()
        if self is QualityDniExtendedNewsPreviewsStatus.SHOW_SNIPPET:
            return show_snippet()
        if self is QualityDniExtendedNewsPreviewsStatus.DESNIPPET:
            return desnippet()
