

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetRestUploadRequestToResponseKind(enum.StrEnum):
    IQ = "iq"

    def visit(self, iq: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetRestUploadRequestToResponseKind.IQ:
            return iq()
