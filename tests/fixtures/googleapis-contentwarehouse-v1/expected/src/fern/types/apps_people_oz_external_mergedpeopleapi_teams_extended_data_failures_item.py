

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiTeamsExtendedDataFailuresItem(enum.StrEnum):
    UNKNOWN_FAILURE = "UNKNOWN_FAILURE"
    MANAGEMENT_CHAIN = "MANAGEMENT_CHAIN"
    REPORTS = "REPORTS"
    DOTTED_LINE_REPORTS = "DOTTED_LINE_REPORTS"
    DOTTED_LINE_MANAGERS = "DOTTED_LINE_MANAGERS"
    ADMINS = "ADMINS"
    ADMIN_TO = "ADMIN_TO"

    def visit(
        self,
        unknown_failure: typing.Callable[[], T_Result],
        management_chain: typing.Callable[[], T_Result],
        reports: typing.Callable[[], T_Result],
        dotted_line_reports: typing.Callable[[], T_Result],
        dotted_line_managers: typing.Callable[[], T_Result],
        admins: typing.Callable[[], T_Result],
        admin_to: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiTeamsExtendedDataFailuresItem.UNKNOWN_FAILURE:
            return unknown_failure()
        if self is AppsPeopleOzExternalMergedpeopleapiTeamsExtendedDataFailuresItem.MANAGEMENT_CHAIN:
            return management_chain()
        if self is AppsPeopleOzExternalMergedpeopleapiTeamsExtendedDataFailuresItem.REPORTS:
            return reports()
        if self is AppsPeopleOzExternalMergedpeopleapiTeamsExtendedDataFailuresItem.DOTTED_LINE_REPORTS:
            return dotted_line_reports()
        if self is AppsPeopleOzExternalMergedpeopleapiTeamsExtendedDataFailuresItem.DOTTED_LINE_MANAGERS:
            return dotted_line_managers()
        if self is AppsPeopleOzExternalMergedpeopleapiTeamsExtendedDataFailuresItem.ADMINS:
            return admins()
        if self is AppsPeopleOzExternalMergedpeopleapiTeamsExtendedDataFailuresItem.ADMIN_TO:
            return admin_to()
