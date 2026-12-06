

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchJobSerializationFormat(enum.StrEnum):
    JSON = "JSON"
    PICKLE = "PICKLE"

    def visit(self, json: typing.Callable[[], T_Result], pickle: typing.Callable[[], T_Result]) -> T_Result:
        if self is BatchJobSerializationFormat.JSON:
            return json()
        if self is BatchJobSerializationFormat.PICKLE:
            return pickle()
