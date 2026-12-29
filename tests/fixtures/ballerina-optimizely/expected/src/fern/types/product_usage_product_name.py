

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProductUsageProductName(enum.StrEnum):
    """
    The product name
    """

    OPTIMIZELY_X_AB_TESTING = "Optimizely X AB Testing"
    CLASSIC_AB_TESTING = "Classic AB Testing"
    PERSONALIZATION = "Personalization"
    MOBILE = "Mobile"
    FULL_STACK = "Full Stack"
    RECOMMENDATIONS = "Recommendations"
    OVER_THE_TOP = "Over The Top"
    IMPRESSIONS = "Impressions"

    def visit(
        self,
        optimizely_x_ab_testing: typing.Callable[[], T_Result],
        classic_ab_testing: typing.Callable[[], T_Result],
        personalization: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        full_stack: typing.Callable[[], T_Result],
        recommendations: typing.Callable[[], T_Result],
        over_the_top: typing.Callable[[], T_Result],
        impressions: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProductUsageProductName.OPTIMIZELY_X_AB_TESTING:
            return optimizely_x_ab_testing()
        if self is ProductUsageProductName.CLASSIC_AB_TESTING:
            return classic_ab_testing()
        if self is ProductUsageProductName.PERSONALIZATION:
            return personalization()
        if self is ProductUsageProductName.MOBILE:
            return mobile()
        if self is ProductUsageProductName.FULL_STACK:
            return full_stack()
        if self is ProductUsageProductName.RECOMMENDATIONS:
            return recommendations()
        if self is ProductUsageProductName.OVER_THE_TOP:
            return over_the_top()
        if self is ProductUsageProductName.IMPRESSIONS:
            return impressions()
