

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PageUpdateCategory(enum.StrEnum):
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
        if self is PageUpdateCategory.ARTICLE:
            return article()
        if self is PageUpdateCategory.CART:
            return cart()
        if self is PageUpdateCategory.CATEGORY:
            return category()
        if self is PageUpdateCategory.CHECKOUT:
            return checkout()
        if self is PageUpdateCategory.HOME:
            return home()
        if self is PageUpdateCategory.LANDING_PAGE:
            return landing_page()
        if self is PageUpdateCategory.PRICING:
            return pricing()
        if self is PageUpdateCategory.PRODUCT_DETAIL:
            return product_detail()
        if self is PageUpdateCategory.SEARCH_RESULTS:
            return search_results()
        if self is PageUpdateCategory.OTHER:
            return other()
