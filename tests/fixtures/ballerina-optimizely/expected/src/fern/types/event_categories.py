

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventCategories(enum.StrEnum):
    """
    Event categories
    """

    ADD_TO_CART = "add_to_cart"
    SAVE = "save"
    SEARCH = "search"
    SHARE = "share"
    PURCHASE = "purchase"
    CONVERT = "convert"
    SIGN_UP = "sign_up"
    SUBSCRIBE = "subscribe"
    OTHER = "other"

    def visit(
        self,
        add_to_cart: typing.Callable[[], T_Result],
        save: typing.Callable[[], T_Result],
        search: typing.Callable[[], T_Result],
        share: typing.Callable[[], T_Result],
        purchase: typing.Callable[[], T_Result],
        convert: typing.Callable[[], T_Result],
        sign_up: typing.Callable[[], T_Result],
        subscribe: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventCategories.ADD_TO_CART:
            return add_to_cart()
        if self is EventCategories.SAVE:
            return save()
        if self is EventCategories.SEARCH:
            return search()
        if self is EventCategories.SHARE:
            return share()
        if self is EventCategories.PURCHASE:
            return purchase()
        if self is EventCategories.CONVERT:
            return convert()
        if self is EventCategories.SIGN_UP:
            return sign_up()
        if self is EventCategories.SUBSCRIBE:
            return subscribe()
        if self is EventCategories.OTHER:
            return other()
