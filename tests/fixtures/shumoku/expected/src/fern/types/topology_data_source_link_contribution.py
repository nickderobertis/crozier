

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyDataSourceLinkContribution(enum.StrEnum):
    ADD = "add"
    UPDATE = "update"

    def visit(self, add: typing.Callable[[], T_Result], update: typing.Callable[[], T_Result]) -> T_Result:
        if self is TopologyDataSourceLinkContribution.ADD:
            return add()
        if self is TopologyDataSourceLinkContribution.UPDATE:
            return update()
