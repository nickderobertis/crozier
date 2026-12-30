

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ItemType(enum.StrEnum):
    """
    The type of the item which has the issue.
    """

    PRODUCT = "PRODUCT"
    SERVICE = "SERVICE"
    BOOKING = "BOOKING"
    DIGITAL_DOWNLOAD = "DIGITAL_DOWNLOAD"

    def visit(
        self,
        product: typing.Callable[[], T_Result],
        service: typing.Callable[[], T_Result],
        booking: typing.Callable[[], T_Result],
        digital_download: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ItemType.PRODUCT:
            return product()
        if self is ItemType.SERVICE:
            return service()
        if self is ItemType.BOOKING:
            return booking()
        if self is ItemType.DIGITAL_DOWNLOAD:
            return digital_download()
