

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VectorConfigurationPatchRequestMetric(enum.StrEnum):
    COSINE = "cosine"
    INNER_PRODUCT = "inner_product"
    L2 = "l2"

    def visit(
        self,
        cosine: typing.Callable[[], T_Result],
        inner_product: typing.Callable[[], T_Result],
        l2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VectorConfigurationPatchRequestMetric.COSINE:
            return cosine()
        if self is VectorConfigurationPatchRequestMetric.INNER_PRODUCT:
            return inner_product()
        if self is VectorConfigurationPatchRequestMetric.L2:
            return l2()
