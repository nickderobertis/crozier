

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Technology(enum.StrEnum):
    """
    Type of technology that was used to detect this item.
    """

    BLUETOOTH = "bluetooth"
    OPTICAL = "optical"
    RFID = "rfid"

    def visit(
        self,
        bluetooth: typing.Callable[[], T_Result],
        optical: typing.Callable[[], T_Result],
        rfid: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Technology.BLUETOOTH:
            return bluetooth()
        if self is Technology.OPTICAL:
            return optical()
        if self is Technology.RFID:
            return rfid()
