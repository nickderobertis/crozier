

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UniquenessCriteriaResourceType(enum.StrEnum):
    """
    Resource type for which custom uniqueness criteria can be configured.
    """

    EMAILTEMPLATE = "emailtemplate"
    PRODUCT = "product"
    PRICE = "price"
    TAX = "tax"
    COUPON = "coupon"
    PRODUCT_RECOMMENDATION = "product_recommendation"
    FILE = "file"
    DOCUMENT_TEMPLATE = "document_template"
    NOTIFICATION_TEMPLATE = "notification_template"
    JOURNEY = "journey"

    def visit(
        self,
        emailtemplate: typing.Callable[[], T_Result],
        product: typing.Callable[[], T_Result],
        price: typing.Callable[[], T_Result],
        tax: typing.Callable[[], T_Result],
        coupon: typing.Callable[[], T_Result],
        product_recommendation: typing.Callable[[], T_Result],
        file: typing.Callable[[], T_Result],
        document_template: typing.Callable[[], T_Result],
        notification_template: typing.Callable[[], T_Result],
        journey: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UniquenessCriteriaResourceType.EMAILTEMPLATE:
            return emailtemplate()
        if self is UniquenessCriteriaResourceType.PRODUCT:
            return product()
        if self is UniquenessCriteriaResourceType.PRICE:
            return price()
        if self is UniquenessCriteriaResourceType.TAX:
            return tax()
        if self is UniquenessCriteriaResourceType.COUPON:
            return coupon()
        if self is UniquenessCriteriaResourceType.PRODUCT_RECOMMENDATION:
            return product_recommendation()
        if self is UniquenessCriteriaResourceType.FILE:
            return file()
        if self is UniquenessCriteriaResourceType.DOCUMENT_TEMPLATE:
            return document_template()
        if self is UniquenessCriteriaResourceType.NOTIFICATION_TEMPLATE:
            return notification_template()
        if self is UniquenessCriteriaResourceType.JOURNEY:
            return journey()
