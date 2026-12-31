

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodsItemTypePaymentSubject(enum.StrEnum):
    """
    Payment item attribute.
    """

    COMMODITY = "COMMODITY"
    EXCISE = "EXCISE"
    SERVICE = "SERVICE"

    def visit(
        self,
        commodity: typing.Callable[[], T_Result],
        excise: typing.Callable[[], T_Result],
        service: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodsItemTypePaymentSubject.COMMODITY:
            return commodity()
        if self is GoodsItemTypePaymentSubject.EXCISE:
            return excise()
        if self is GoodsItemTypePaymentSubject.SERVICE:
            return service()
