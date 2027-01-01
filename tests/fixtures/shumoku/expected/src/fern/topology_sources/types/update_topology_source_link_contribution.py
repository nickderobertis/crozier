

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateTopologySourceLinkContribution(enum.StrEnum):
    ADD = "add"
    UPDATE = "update"

    def visit(self, add: typing.Callable[[], T_Result], update: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpdateTopologySourceLinkContribution.ADD:
            return add()
        if self is UpdateTopologySourceLinkContribution.UPDATE:
            return update()
