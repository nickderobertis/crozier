

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ToolKind(enum.StrEnum):
    """
    ACP tool categories (mirrors agentclientprotocol.com schema).
    """

    READ = "read"
    EDIT = "edit"
    DELETE = "delete"
    MOVE = "move"
    SEARCH = "search"
    EXECUTE = "execute"
    THINK = "think"
    FETCH = "fetch"
    SWITCH_MODE = "switch_mode"
    OTHER = "other"

    def visit(
        self,
        read: typing.Callable[[], T_Result],
        edit: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        move: typing.Callable[[], T_Result],
        search: typing.Callable[[], T_Result],
        execute: typing.Callable[[], T_Result],
        think: typing.Callable[[], T_Result],
        fetch: typing.Callable[[], T_Result],
        switch_mode: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ToolKind.READ:
            return read()
        if self is ToolKind.EDIT:
            return edit()
        if self is ToolKind.DELETE:
            return delete()
        if self is ToolKind.MOVE:
            return move()
        if self is ToolKind.SEARCH:
            return search()
        if self is ToolKind.EXECUTE:
            return execute()
        if self is ToolKind.THINK:
            return think()
        if self is ToolKind.FETCH:
            return fetch()
        if self is ToolKind.SWITCH_MODE:
            return switch_mode()
        if self is ToolKind.OTHER:
            return other()
