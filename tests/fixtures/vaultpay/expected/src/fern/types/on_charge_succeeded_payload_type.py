

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OnChargeSucceededPayloadType(enum.StrEnum):
    CHARGE_SUCCEEDED = "charge.succeeded"

    def visit(self, charge_succeeded: typing.Callable[[], T_Result]) -> T_Result:
        if self is OnChargeSucceededPayloadType.CHARGE_SUCCEEDED:
            return charge_succeeded()
