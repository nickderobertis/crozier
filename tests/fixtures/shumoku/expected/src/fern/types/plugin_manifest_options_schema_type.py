

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PluginManifestOptionsSchemaType(enum.StrEnum):
    OBJECT = "object"

    def visit(self, object: typing.Callable[[], T_Result]) -> T_Result:
        if self is PluginManifestOptionsSchemaType.OBJECT:
            return object()
