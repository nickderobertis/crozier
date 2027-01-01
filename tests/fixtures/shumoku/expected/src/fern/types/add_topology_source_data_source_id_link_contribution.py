

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddTopologySourceDataSourceIdLinkContribution(enum.StrEnum):
    ADD = "add"
    UPDATE = "update"

    def visit(self, add: typing.Callable[[], T_Result], update: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddTopologySourceDataSourceIdLinkContribution.ADD:
            return add()
        if self is AddTopologySourceDataSourceIdLinkContribution.UPDATE:
            return update()
