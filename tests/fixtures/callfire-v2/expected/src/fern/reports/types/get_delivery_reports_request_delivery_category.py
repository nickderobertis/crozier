

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetDeliveryReportsRequestDeliveryCategory(enum.StrEnum):
    NO_DATA = "NO_DATA"
    OPTED_OUT = "OPTED_OUT"
    BOUNCED = "BOUNCED"
    NO_CREDITS = "NO_CREDITS"
    DELIVERED = "DELIVERED"

    def visit(
        self,
        no_data: typing.Callable[[], T_Result],
        opted_out: typing.Callable[[], T_Result],
        bounced: typing.Callable[[], T_Result],
        no_credits: typing.Callable[[], T_Result],
        delivered: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetDeliveryReportsRequestDeliveryCategory.NO_DATA:
            return no_data()
        if self is GetDeliveryReportsRequestDeliveryCategory.OPTED_OUT:
            return opted_out()
        if self is GetDeliveryReportsRequestDeliveryCategory.BOUNCED:
            return bounced()
        if self is GetDeliveryReportsRequestDeliveryCategory.NO_CREDITS:
            return no_credits()
        if self is GetDeliveryReportsRequestDeliveryCategory.DELIVERED:
            return delivered()
