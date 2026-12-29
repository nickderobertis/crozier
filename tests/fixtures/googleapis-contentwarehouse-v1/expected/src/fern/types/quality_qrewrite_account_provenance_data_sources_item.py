

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityQrewriteAccountProvenanceDataSourcesItem(enum.StrEnum):
    UNKNOWN_MULTI_ACCOUNT_DATA_SOURCE = "UNKNOWN_MULTI_ACCOUNT_DATA_SOURCE"
    PRODUCTIVITY_ACCOUNT = "PRODUCTIVITY_ACCOUNT"
    ASSISTANT_SHARED_CONTACT = "ASSISTANT_SHARED_CONTACT"
    CALENDAR_EVENT_TITLES = "CALENDAR_EVENT_TITLES"

    def visit(
        self,
        unknown_multi_account_data_source: typing.Callable[[], T_Result],
        productivity_account: typing.Callable[[], T_Result],
        assistant_shared_contact: typing.Callable[[], T_Result],
        calendar_event_titles: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityQrewriteAccountProvenanceDataSourcesItem.UNKNOWN_MULTI_ACCOUNT_DATA_SOURCE:
            return unknown_multi_account_data_source()
        if self is QualityQrewriteAccountProvenanceDataSourcesItem.PRODUCTIVITY_ACCOUNT:
            return productivity_account()
        if self is QualityQrewriteAccountProvenanceDataSourcesItem.ASSISTANT_SHARED_CONTACT:
            return assistant_shared_contact()
        if self is QualityQrewriteAccountProvenanceDataSourcesItem.CALENDAR_EVENT_TITLES:
            return calendar_event_titles()
