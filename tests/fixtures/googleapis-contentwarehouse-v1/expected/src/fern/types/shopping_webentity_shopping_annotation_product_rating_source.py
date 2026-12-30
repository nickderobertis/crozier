

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ShoppingWebentityShoppingAnnotationProductRatingSource(enum.StrEnum):
    PRODUCT_RATING_SOURCE_UNKNOWN = "PRODUCT_RATING_SOURCE_UNKNOWN"
    PRODUCT_RATING_SOURCE_CRAWLED_DATA = "PRODUCT_RATING_SOURCE_CRAWLED_DATA"

    def visit(
        self,
        product_rating_source_unknown: typing.Callable[[], T_Result],
        product_rating_source_crawled_data: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ShoppingWebentityShoppingAnnotationProductRatingSource.PRODUCT_RATING_SOURCE_UNKNOWN:
            return product_rating_source_unknown()
        if self is ShoppingWebentityShoppingAnnotationProductRatingSource.PRODUCT_RATING_SOURCE_CRAWLED_DATA:
            return product_rating_source_crawled_data()
