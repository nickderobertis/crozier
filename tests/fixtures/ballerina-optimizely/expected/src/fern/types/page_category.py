

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PageCategory(enum.StrEnum):
    """
    The category this Page is grouped under
    """

    ARTICLE = "article"
    CART = "cart"
    CATEGORY = "category"
    CHECKOUT = "checkout"
    HOME = "home"
    LANDING_PAGE = "landing_page"
    PRICING = "pricing"
    PRODUCT_DETAIL = "product_detail"
    SEARCH_RESULTS = "search_results"
    OTHER = "other"

    def visit(
        self,
        article: typing.Callable[[], T_Result],
        cart: typing.Callable[[], T_Result],
        category: typing.Callable[[], T_Result],
        checkout: typing.Callable[[], T_Result],
        home: typing.Callable[[], T_Result],
        landing_page: typing.Callable[[], T_Result],
        pricing: typing.Callable[[], T_Result],
        product_detail: typing.Callable[[], T_Result],
        search_results: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PageCategory.ARTICLE:
            return article()
        if self is PageCategory.CART:
            return cart()
        if self is PageCategory.CATEGORY:
            return category()
        if self is PageCategory.CHECKOUT:
            return checkout()
        if self is PageCategory.HOME:
            return home()
        if self is PageCategory.LANDING_PAGE:
            return landing_page()
        if self is PageCategory.PRICING:
            return pricing()
        if self is PageCategory.PRODUCT_DETAIL:
            return product_detail()
        if self is PageCategory.SEARCH_RESULTS:
            return search_results()
        if self is PageCategory.OTHER:
            return other()
