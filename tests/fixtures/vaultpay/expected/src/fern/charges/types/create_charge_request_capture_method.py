

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateChargeRequestCaptureMethod(enum.StrEnum):
    """
    `automatic` — Charge is captured immediately.
    `manual` — Authorize only; call `/charges/{id}/capture` to capture.
    """

    AUTOMATIC = "automatic"
    MANUAL = "manual"

    def visit(self, automatic: typing.Callable[[], T_Result], manual: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateChargeRequestCaptureMethod.AUTOMATIC:
            return automatic()
        if self is CreateChargeRequestCaptureMethod.MANUAL:
            return manual()
