

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteApiNotesIdCollaboratorsRequestUserIdOne(enum.StrEnum):
    SELF = "self"

    def visit(self, self_: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeleteApiNotesIdCollaboratorsRequestUserIdOne.SELF:
            return self_()
