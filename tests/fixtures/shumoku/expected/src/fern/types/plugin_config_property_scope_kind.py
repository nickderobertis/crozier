

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PluginConfigPropertyScopeKind(enum.StrEnum):
    INCLUDE = "include"
    EXCLUDE = "exclude"

    def visit(self, include: typing.Callable[[], T_Result], exclude: typing.Callable[[], T_Result]) -> T_Result:
        if self is PluginConfigPropertyScopeKind.INCLUDE:
            return include()
        if self is PluginConfigPropertyScopeKind.EXCLUDE:
            return exclude()
