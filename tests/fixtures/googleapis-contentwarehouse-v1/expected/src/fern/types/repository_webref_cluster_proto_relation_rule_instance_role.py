

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefClusterProtoRelationRuleInstanceRole(enum.StrEnum):
    SOURCE = "SOURCE"
    TARGET = "TARGET"
    SET = "SET"

    def visit(
        self,
        source: typing.Callable[[], T_Result],
        target: typing.Callable[[], T_Result],
        set_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefClusterProtoRelationRuleInstanceRole.SOURCE:
            return source()
        if self is RepositoryWebrefClusterProtoRelationRuleInstanceRole.TARGET:
            return target()
        if self is RepositoryWebrefClusterProtoRelationRuleInstanceRole.SET:
            return set_()
