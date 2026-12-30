

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityShoppingShoppingAttachmentOfferCondition(enum.StrEnum):
    CONDITION_UNKNOWN = "CONDITION_UNKNOWN"
    CONDITION_NEW = "CONDITION_NEW"
    CONDITION_REFURBISHED = "CONDITION_REFURBISHED"
    CONDITION_USED = "CONDITION_USED"
    CONDITION_OTHER = "CONDITION_OTHER"

    def visit(
        self,
        condition_unknown: typing.Callable[[], T_Result],
        condition_new: typing.Callable[[], T_Result],
        condition_refurbished: typing.Callable[[], T_Result],
        condition_used: typing.Callable[[], T_Result],
        condition_other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityShoppingShoppingAttachmentOfferCondition.CONDITION_UNKNOWN:
            return condition_unknown()
        if self is QualityShoppingShoppingAttachmentOfferCondition.CONDITION_NEW:
            return condition_new()
        if self is QualityShoppingShoppingAttachmentOfferCondition.CONDITION_REFURBISHED:
            return condition_refurbished()
        if self is QualityShoppingShoppingAttachmentOfferCondition.CONDITION_USED:
            return condition_used()
        if self is QualityShoppingShoppingAttachmentOfferCondition.CONDITION_OTHER:
            return condition_other()
