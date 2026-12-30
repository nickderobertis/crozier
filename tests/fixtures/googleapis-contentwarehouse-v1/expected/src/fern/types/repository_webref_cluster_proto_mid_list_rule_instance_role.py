

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefClusterProtoMidListRuleInstanceRole(enum.StrEnum):
    ELEMENT = "ELEMENT"
    SET = "SET"

    def visit(self, element: typing.Callable[[], T_Result], set_: typing.Callable[[], T_Result]) -> T_Result:
        if self is RepositoryWebrefClusterProtoMidListRuleInstanceRole.ELEMENT:
            return element()
        if self is RepositoryWebrefClusterProtoMidListRuleInstanceRole.SET:
            return set_()
