

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextMetric(enum.StrEnum):
    COSINE = "cosine"
    INNER_PRODUCT = "inner_product"
    L2 = "l2"
    L1 = "l1"

    def visit(
        self,
        cosine: typing.Callable[[], T_Result],
        inner_product: typing.Callable[[], T_Result],
        l2: typing.Callable[[], T_Result],
        l1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextMetric.COSINE:
            return cosine()
        if self is ContextMetric.INNER_PRODUCT:
            return inner_product()
        if self is ContextMetric.L2:
            return l2()
        if self is ContextMetric.L1:
            return l1()
