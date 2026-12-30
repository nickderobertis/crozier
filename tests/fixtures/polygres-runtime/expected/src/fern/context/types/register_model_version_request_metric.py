

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RegisterModelVersionRequestMetric(enum.StrEnum):
    L2 = "l2"
    INNER_PRODUCT = "inner_product"
    COSINE = "cosine"
    L1 = "l1"

    def visit(
        self,
        l2: typing.Callable[[], T_Result],
        inner_product: typing.Callable[[], T_Result],
        cosine: typing.Callable[[], T_Result],
        l1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RegisterModelVersionRequestMetric.L2:
            return l2()
        if self is RegisterModelVersionRequestMetric.INNER_PRODUCT:
            return inner_product()
        if self is RegisterModelVersionRequestMetric.COSINE:
            return cosine()
        if self is RegisterModelVersionRequestMetric.L1:
            return l1()
