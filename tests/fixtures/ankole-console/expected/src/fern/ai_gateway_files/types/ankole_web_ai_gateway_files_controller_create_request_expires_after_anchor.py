

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfterAnchor(enum.StrEnum):
    CREATED_AT = "created_at"

    def visit(self, created_at: typing.Callable[[], T_Result]) -> T_Result:
        if self is AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfterAnchor.CREATED_AT:
            return created_at()
