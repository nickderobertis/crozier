

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DisputeChannel(enum.StrEnum):
    """
    The channel where the customer created the dispute.
    """

    INTERNAL = "INTERNAL"
    EXTERNAL = "EXTERNAL"
    ALERT = "ALERT"

    def visit(
        self,
        internal: typing.Callable[[], T_Result],
        external: typing.Callable[[], T_Result],
        alert: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DisputeChannel.INTERNAL:
            return internal()
        if self is DisputeChannel.EXTERNAL:
            return external()
        if self is DisputeChannel.ALERT:
            return alert()
