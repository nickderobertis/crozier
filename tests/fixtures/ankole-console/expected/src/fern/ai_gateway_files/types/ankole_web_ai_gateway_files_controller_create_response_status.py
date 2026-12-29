

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AnkoleWebAiGatewayFilesControllerCreateResponseStatus(enum.StrEnum):
    PROCESSED = "processed"

    def visit(self, processed: typing.Callable[[], T_Result]) -> T_Result:
        if self is AnkoleWebAiGatewayFilesControllerCreateResponseStatus.PROCESSED:
            return processed()
