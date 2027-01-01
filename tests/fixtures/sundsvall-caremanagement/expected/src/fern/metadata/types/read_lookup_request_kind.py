

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ReadLookupRequestKind(enum.StrEnum):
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
        if self is ReadLookupRequestKind.CATEGORY:
            return category()
        if self is ReadLookupRequestKind.STATUS:
            return status()
        if self is ReadLookupRequestKind.TYPE:
            return type()
        if self is ReadLookupRequestKind.ROLE:
            return role()
        if self is ReadLookupRequestKind.CONTACT_REASON:
            return contact_reason()
        if self is ReadLookupRequestKind.JOURNAL_ENTRY_TYPE:
            return journal_entry_type()
