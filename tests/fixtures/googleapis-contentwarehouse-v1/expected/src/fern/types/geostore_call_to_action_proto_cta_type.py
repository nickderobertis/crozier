

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreCallToActionProtoCtaType(enum.StrEnum):
    """
    Required.
    """

    CTA_TYPE_UNSPECIFIED = "CTA_TYPE_UNSPECIFIED"
    CTA_TYPE_BOOK = "CTA_TYPE_BOOK"
    CTA_TYPE_BUY = "CTA_TYPE_BUY"
    CTA_TYPE_ORDER_ONLINE = "CTA_TYPE_ORDER_ONLINE"
    CTA_TYPE_LEARN_MORE = "CTA_TYPE_LEARN_MORE"
    CTA_TYPE_SIGN_UP = "CTA_TYPE_SIGN_UP"
    CTA_TYPE_GET_OFFER = "CTA_TYPE_GET_OFFER"

    def visit(
        self,
        cta_type_unspecified: typing.Callable[[], T_Result],
        cta_type_book: typing.Callable[[], T_Result],
        cta_type_buy: typing.Callable[[], T_Result],
        cta_type_order_online: typing.Callable[[], T_Result],
        cta_type_learn_more: typing.Callable[[], T_Result],
        cta_type_sign_up: typing.Callable[[], T_Result],
        cta_type_get_offer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreCallToActionProtoCtaType.CTA_TYPE_UNSPECIFIED:
            return cta_type_unspecified()
        if self is GeostoreCallToActionProtoCtaType.CTA_TYPE_BOOK:
            return cta_type_book()
        if self is GeostoreCallToActionProtoCtaType.CTA_TYPE_BUY:
            return cta_type_buy()
        if self is GeostoreCallToActionProtoCtaType.CTA_TYPE_ORDER_ONLINE:
            return cta_type_order_online()
        if self is GeostoreCallToActionProtoCtaType.CTA_TYPE_LEARN_MORE:
            return cta_type_learn_more()
        if self is GeostoreCallToActionProtoCtaType.CTA_TYPE_SIGN_UP:
            return cta_type_sign_up()
        if self is GeostoreCallToActionProtoCtaType.CTA_TYPE_GET_OFFER:
            return cta_type_get_offer()
