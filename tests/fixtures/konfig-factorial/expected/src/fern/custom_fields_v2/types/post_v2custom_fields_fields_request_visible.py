

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV2CustomFieldsFieldsRequestVisible(enum.StrEnum):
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
        if self is PostV2CustomFieldsFieldsRequestVisible.OWNED:
            return owned()
        if self is PostV2CustomFieldsFieldsRequestVisible.REPORTEES:
            return reportees()
        if self is PostV2CustomFieldsFieldsRequestVisible.TEAM_LEADER:
            return team_leader()
        if self is PostV2CustomFieldsFieldsRequestVisible.EVERYBODY:
            return everybody()
