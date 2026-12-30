

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityShoppingShoppingAttachmentOfferControlType(enum.StrEnum):
    OFFER_CONTROL_TYPE_UNKNOWN = "OFFER_CONTROL_TYPE_UNKNOWN"
    OFFER_CONTROL_TYPE_MERCHANT_MANAGED = "OFFER_CONTROL_TYPE_MERCHANT_MANAGED"
    OFFER_CONTROL_TYPE_UNMANAGED = "OFFER_CONTROL_TYPE_UNMANAGED"

    def visit(
        self,
        offer_control_type_unknown: typing.Callable[[], T_Result],
        offer_control_type_merchant_managed: typing.Callable[[], T_Result],
        offer_control_type_unmanaged: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityShoppingShoppingAttachmentOfferControlType.OFFER_CONTROL_TYPE_UNKNOWN:
            return offer_control_type_unknown()
        if self is QualityShoppingShoppingAttachmentOfferControlType.OFFER_CONTROL_TYPE_MERCHANT_MANAGED:
            return offer_control_type_merchant_managed()
        if self is QualityShoppingShoppingAttachmentOfferControlType.OFFER_CONTROL_TYPE_UNMANAGED:
            return offer_control_type_unmanaged()
