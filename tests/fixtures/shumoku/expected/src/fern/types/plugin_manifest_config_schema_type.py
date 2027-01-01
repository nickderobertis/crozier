

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PluginManifestConfigSchemaType(enum.StrEnum):
    OBJECT = "object"

    def visit(self, object: typing.Callable[[], T_Result]) -> T_Result:
        if self is PluginManifestConfigSchemaType.OBJECT:
            return object()
