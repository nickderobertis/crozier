

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApplicationSuggestionTypeSlug(enum.StrEnum):
    """
    The errand type slug to create the application against
    """

    FINANCIAL_ASSISTANCE_NEW = "financial-assistance-new"
    FINANCIAL_ASSISTANCE_RENEWAL = "financial-assistance-renewal"
    FINANCIAL_ASSISTANCE_SUPPLEMENTARY = "financial-assistance-supplementary"

    def visit(
        self,
        financial_assistance_new: typing.Callable[[], T_Result],
        financial_assistance_renewal: typing.Callable[[], T_Result],
        financial_assistance_supplementary: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ApplicationSuggestionTypeSlug.FINANCIAL_ASSISTANCE_NEW:
            return financial_assistance_new()
        if self is ApplicationSuggestionTypeSlug.FINANCIAL_ASSISTANCE_RENEWAL:
            return financial_assistance_renewal()
        if self is ApplicationSuggestionTypeSlug.FINANCIAL_ASSISTANCE_SUPPLEMENTARY:
            return financial_assistance_supplementary()
