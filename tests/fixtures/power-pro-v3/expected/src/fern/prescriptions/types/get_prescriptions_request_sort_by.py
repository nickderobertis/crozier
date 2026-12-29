

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetPrescriptionsRequestSortBy(enum.StrEnum):
    ORDER = "order"
    CREATED_AT = "created_at"

    def visit(self, order: typing.Callable[[], T_Result], created_at: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetPrescriptionsRequestSortBy.ORDER:
            return order()
        if self is GetPrescriptionsRequestSortBy.CREATED_AT:
            return created_at()
