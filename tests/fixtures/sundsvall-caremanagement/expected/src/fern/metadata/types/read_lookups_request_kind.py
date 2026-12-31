

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ReadLookupsRequestKind(enum.StrEnum):
    CATEGORY = "CATEGORY"
    STATUS = "STATUS"
    TYPE = "TYPE"
    ROLE = "ROLE"
    CONTACT_REASON = "CONTACT_REASON"
    JOURNAL_ENTRY_TYPE = "JOURNAL_ENTRY_TYPE"

    def visit(
        self,
        category: typing.Callable[[], T_Result],
        status: typing.Callable[[], T_Result],
        type: typing.Callable[[], T_Result],
        role: typing.Callable[[], T_Result],
        contact_reason: typing.Callable[[], T_Result],
        journal_entry_type: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReadLookupsRequestKind.CATEGORY:
            return category()
        if self is ReadLookupsRequestKind.STATUS:
            return status()
        if self is ReadLookupsRequestKind.TYPE:
            return type()
        if self is ReadLookupsRequestKind.ROLE:
            return role()
        if self is ReadLookupsRequestKind.CONTACT_REASON:
            return contact_reason()
        if self is ReadLookupsRequestKind.JOURNAL_ENTRY_TYPE:
            return journal_entry_type()
