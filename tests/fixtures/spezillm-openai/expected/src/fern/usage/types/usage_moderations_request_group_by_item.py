

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UsageModerationsRequestGroupByItem(enum.StrEnum):
    PROJECT_ID = "project_id"
    USER_ID = "user_id"
    API_KEY_ID = "api_key_id"
    MODEL = "model"

    def visit(
        self,
        project_id: typing.Callable[[], T_Result],
        user_id: typing.Callable[[], T_Result],
        api_key_id: typing.Callable[[], T_Result],
        model: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UsageModerationsRequestGroupByItem.PROJECT_ID:
            return project_id()
        if self is UsageModerationsRequestGroupByItem.USER_ID:
            return user_id()
        if self is UsageModerationsRequestGroupByItem.API_KEY_ID:
            return api_key_id()
        if self is UsageModerationsRequestGroupByItem.MODEL:
            return model()
