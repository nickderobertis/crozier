

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetricSpecificationV1Category(enum.StrEnum):
    """
    Metric category.
    """

    CAPACITY = "Capacity"
    TRANSACTION = "Transaction"

    def visit(self, capacity: typing.Callable[[], T_Result], transaction: typing.Callable[[], T_Result]) -> T_Result:
        if self is MetricSpecificationV1Category.CAPACITY:
            return capacity()
        if self is MetricSpecificationV1Category.TRANSACTION:
            return transaction()
