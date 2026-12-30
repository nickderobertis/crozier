

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetRestUploadRequestToResponseType(enum.StrEnum):
    RESULT = "result"

    def visit(self, result: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetRestUploadRequestToResponseType.RESULT:
            return result()
