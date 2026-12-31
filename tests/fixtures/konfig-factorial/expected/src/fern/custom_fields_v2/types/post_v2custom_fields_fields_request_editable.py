

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV2CustomFieldsFieldsRequestEditable(enum.StrEnum):
    OWNED = "owned"
    REPORTEES = "reportees"
    TEAM_LEADER = "team_leader"
    EVERYBODY = "everybody"

    def visit(
        self,
        owned: typing.Callable[[], T_Result],
        reportees: typing.Callable[[], T_Result],
        team_leader: typing.Callable[[], T_Result],
        everybody: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostV2CustomFieldsFieldsRequestEditable.OWNED:
            return owned()
        if self is PostV2CustomFieldsFieldsRequestEditable.REPORTEES:
            return reportees()
        if self is PostV2CustomFieldsFieldsRequestEditable.TEAM_LEADER:
            return team_leader()
        if self is PostV2CustomFieldsFieldsRequestEditable.EVERYBODY:
            return everybody()
