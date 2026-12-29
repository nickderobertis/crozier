

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CustomModelCreateRequestArtifactType(enum.StrEnum):
    FULL = "full"
    LORA = "lora"

    def visit(self, full: typing.Callable[[], T_Result], lora: typing.Callable[[], T_Result]) -> T_Result:
        if self is CustomModelCreateRequestArtifactType.FULL:
            return full()
        if self is CustomModelCreateRequestArtifactType.LORA:
            return lora()
