

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityShoppingShoppingAttachmentOfferRefType(enum.StrEnum):
    REFERENCE_TYPE_UNKNOWN = "REFERENCE_TYPE_UNKNOWN"
    REFERENCE_TYPE_MAIN_OFFER_PAGE = "REFERENCE_TYPE_MAIN_OFFER_PAGE"
    REFERENCE_TYPE_OUTLINK = "REFERENCE_TYPE_OUTLINK"

    def visit(
        self,
        reference_type_unknown: typing.Callable[[], T_Result],
        reference_type_main_offer_page: typing.Callable[[], T_Result],
        reference_type_outlink: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityShoppingShoppingAttachmentOfferRefType.REFERENCE_TYPE_UNKNOWN:
            return reference_type_unknown()
        if self is QualityShoppingShoppingAttachmentOfferRefType.REFERENCE_TYPE_MAIN_OFFER_PAGE:
            return reference_type_main_offer_page()
        if self is QualityShoppingShoppingAttachmentOfferRefType.REFERENCE_TYPE_OUTLINK:
            return reference_type_outlink()
