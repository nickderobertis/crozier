

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantVerticalsHomeautomationProtoConciergeFeaturesConciergeProductFeaturesItem(enum.StrEnum):
    UNKNOWN_PRODUCT_FEATURE = "UNKNOWN_PRODUCT_FEATURE"
    E911 = "E911"

    def visit(
        self, unknown_product_feature: typing.Callable[[], T_Result], e911: typing.Callable[[], T_Result]
    ) -> T_Result:
        if (
            self
            is AssistantVerticalsHomeautomationProtoConciergeFeaturesConciergeProductFeaturesItem.UNKNOWN_PRODUCT_FEATURE
        ):
            return unknown_product_feature()
        if self is AssistantVerticalsHomeautomationProtoConciergeFeaturesConciergeProductFeaturesItem.E911:
            return e911()
