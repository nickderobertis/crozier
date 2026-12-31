

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV1WorkspacesWsIdChatConversationsRequestArchived(enum.StrEnum):
    ACTIVE = "active"
    ARCHIVED = "archived"
    ALL = "all"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        archived: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV1WorkspacesWsIdChatConversationsRequestArchived.ACTIVE:
            return active()
        if self is GetApiV1WorkspacesWsIdChatConversationsRequestArchived.ARCHIVED:
            return archived()
        if self is GetApiV1WorkspacesWsIdChatConversationsRequestArchived.ALL:
            return all_()
