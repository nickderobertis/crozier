

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationCanaryResultPayloadV1Status(enum.StrEnum):
    SUCCEEDED = "succeeded"

    def visit(self, succeeded: typing.Callable[[], T_Result]) -> T_Result:
        if self is PublicationCanaryResultPayloadV1Status.SUCCEEDED:
            return succeeded()
