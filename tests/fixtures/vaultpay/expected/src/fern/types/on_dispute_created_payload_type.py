

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OnDisputeCreatedPayloadType(enum.StrEnum):
    DISPUTE_CREATED = "dispute.created"

    def visit(self, dispute_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is OnDisputeCreatedPayloadType.DISPUTE_CREATED:
            return dispute_created()
