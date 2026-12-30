

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AnkoleWebAiGatewayFilesControllerCreateResponsePurpose(enum.StrEnum):
    VISION = "vision"

    def visit(self, vision: typing.Callable[[], T_Result]) -> T_Result:
        if self is AnkoleWebAiGatewayFilesControllerCreateResponsePurpose.VISION:
            return vision()
