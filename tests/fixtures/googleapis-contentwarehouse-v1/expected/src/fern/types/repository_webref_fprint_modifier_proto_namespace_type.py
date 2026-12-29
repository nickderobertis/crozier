

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefFprintModifierProtoNamespaceType(enum.StrEnum):
    NAMESPACE_DEFAULT = "NAMESPACE_DEFAULT"
    NAMESPACE_WEBIT = "NAMESPACE_WEBIT"

    def visit(
        self, namespace_default: typing.Callable[[], T_Result], namespace_webit: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is RepositoryWebrefFprintModifierProtoNamespaceType.NAMESPACE_DEFAULT:
            return namespace_default()
        if self is RepositoryWebrefFprintModifierProtoNamespaceType.NAMESPACE_WEBIT:
            return namespace_webit()
