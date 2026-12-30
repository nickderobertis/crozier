

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SourcePredefinedSource(enum.StrEnum):
    """
    Predefined content source for Google Apps.
    """

    NONE = "NONE"
    QUERY_HISTORY = "QUERY_HISTORY"
    PERSON = "PERSON"
    GOOGLE_DRIVE = "GOOGLE_DRIVE"
    GOOGLE_GMAIL = "GOOGLE_GMAIL"
    GOOGLE_SITES = "GOOGLE_SITES"
    GOOGLE_GROUPS = "GOOGLE_GROUPS"
    GOOGLE_CALENDAR = "GOOGLE_CALENDAR"
    GOOGLE_KEEP = "GOOGLE_KEEP"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        query_history: typing.Callable[[], T_Result],
        person: typing.Callable[[], T_Result],
        google_drive: typing.Callable[[], T_Result],
        google_gmail: typing.Callable[[], T_Result],
        google_sites: typing.Callable[[], T_Result],
        google_groups: typing.Callable[[], T_Result],
        google_calendar: typing.Callable[[], T_Result],
        google_keep: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SourcePredefinedSource.NONE:
            return none()
        if self is SourcePredefinedSource.QUERY_HISTORY:
            return query_history()
        if self is SourcePredefinedSource.PERSON:
            return person()
        if self is SourcePredefinedSource.GOOGLE_DRIVE:
            return google_drive()
        if self is SourcePredefinedSource.GOOGLE_GMAIL:
            return google_gmail()
        if self is SourcePredefinedSource.GOOGLE_SITES:
            return google_sites()
        if self is SourcePredefinedSource.GOOGLE_GROUPS:
            return google_groups()
        if self is SourcePredefinedSource.GOOGLE_CALENDAR:
            return google_calendar()
        if self is SourcePredefinedSource.GOOGLE_KEEP:
            return google_keep()
