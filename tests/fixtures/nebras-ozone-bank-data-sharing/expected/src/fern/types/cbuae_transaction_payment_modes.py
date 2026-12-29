

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeTransactionPaymentModes(enum.StrEnum):
    """
    The mode of payment
    """

    ONLINE = "Online"
    OFFLINE = "Offline"
    BATCH = "Batch"

    def visit(
        self,
        online: typing.Callable[[], T_Result],
        offline: typing.Callable[[], T_Result],
        batch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CbuaeTransactionPaymentModes.ONLINE:
            return online()
        if self is CbuaeTransactionPaymentModes.OFFLINE:
            return offline()
        if self is CbuaeTransactionPaymentModes.BATCH:
            return batch()
