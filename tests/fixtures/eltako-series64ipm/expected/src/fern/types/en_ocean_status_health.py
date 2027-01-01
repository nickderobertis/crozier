

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnOceanStatusHealth(enum.StrEnum):
    """
    Health status of the EnOcean chip communication
    """

    UNKNOWN = "unknown"
    OK = "ok"
    CHIP_COMMUNICATION_FAILED = "chipCommunicationFailed"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        ok: typing.Callable[[], T_Result],
        chip_communication_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnOceanStatusHealth.UNKNOWN:
            return unknown()
        if self is EnOceanStatusHealth.OK:
            return ok()
        if self is EnOceanStatusHealth.CHIP_COMMUNICATION_FAILED:
            return chip_communication_failed()
