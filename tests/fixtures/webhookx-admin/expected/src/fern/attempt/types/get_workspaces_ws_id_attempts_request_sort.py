

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetWorkspacesWsIdAttemptsRequestSort(enum.StrEnum):
    ID_DESC = "id.desc"
    ID_ASC = "id.asc"

    def visit(self, id_desc: typing.Callable[[], T_Result], id_asc: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetWorkspacesWsIdAttemptsRequestSort.ID_DESC:
            return id_desc()
        if self is GetWorkspacesWsIdAttemptsRequestSort.ID_ASC:
            return id_asc()
