

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AnkoleWebAiGatewayFilesControllerIndexRequestPurpose(enum.StrEnum):
    VISION = "vision"

    def visit(self, vision: typing.Callable[[], T_Result]) -> T_Result:
        if self is AnkoleWebAiGatewayFilesControllerIndexRequestPurpose.VISION:
            return vision()
