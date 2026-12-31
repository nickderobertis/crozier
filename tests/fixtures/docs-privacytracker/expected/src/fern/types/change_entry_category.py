

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangeEntryCategory(enum.StrEnum):
    """
    Left out on privacy-label changes. The app reads a missing
    category as `privacy-label`.
    """

    PRIVACY_LABEL = "privacy-label"
    PRIVACY_POLICY = "privacy-policy"
    ACCESSIBILITY = "accessibility"
    AGE_RATING = "age-rating"

    def visit(
        self,
        privacy_label: typing.Callable[[], T_Result],
        privacy_policy: typing.Callable[[], T_Result],
        accessibility: typing.Callable[[], T_Result],
        age_rating: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChangeEntryCategory.PRIVACY_LABEL:
            return privacy_label()
        if self is ChangeEntryCategory.PRIVACY_POLICY:
            return privacy_policy()
        if self is ChangeEntryCategory.ACCESSIBILITY:
            return accessibility()
        if self is ChangeEntryCategory.AGE_RATING:
            return age_rating()
