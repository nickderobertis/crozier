

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class FileReportRequestReason(enum.StrEnum):
    SCAM = "scam"
    CHILD_SAFETY = "child_safety"
    VIOLENCE_OR_HATE = "violence_or_hate"
    PERSONAL_DATA = "personal_data"
    COPYRIGHT = "copyright"
    ADULT = "adult"
    SPAM = "spam"
    OTHER = "other"

    def visit(
        self,
        scam: typing.Callable[[], T_Result],
        child_safety: typing.Callable[[], T_Result],
        violence_or_hate: typing.Callable[[], T_Result],
        personal_data: typing.Callable[[], T_Result],
        copyright: typing.Callable[[], T_Result],
        adult: typing.Callable[[], T_Result],
        spam: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FileReportRequestReason.SCAM:
            return scam()
        if self is FileReportRequestReason.CHILD_SAFETY:
            return child_safety()
        if self is FileReportRequestReason.VIOLENCE_OR_HATE:
            return violence_or_hate()
        if self is FileReportRequestReason.PERSONAL_DATA:
            return personal_data()
        if self is FileReportRequestReason.COPYRIGHT:
            return copyright()
        if self is FileReportRequestReason.ADULT:
            return adult()
        if self is FileReportRequestReason.SPAM:
            return spam()
        if self is FileReportRequestReason.OTHER:
            return other()
