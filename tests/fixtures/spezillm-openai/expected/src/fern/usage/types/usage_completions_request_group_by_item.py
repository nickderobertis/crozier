

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UsageCompletionsRequestGroupByItem(enum.StrEnum):
    PROJECT_ID = "project_id"
    USER_ID = "user_id"
    API_KEY_ID = "api_key_id"
    MODEL = "model"
    BATCH = "batch"

    def visit(
        self,
        project_id: typing.Callable[[], T_Result],
        user_id: typing.Callable[[], T_Result],
        api_key_id: typing.Callable[[], T_Result],
        model: typing.Callable[[], T_Result],
        batch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UsageCompletionsRequestGroupByItem.PROJECT_ID:
            return project_id()
        if self is UsageCompletionsRequestGroupByItem.USER_ID:
            return user_id()
        if self is UsageCompletionsRequestGroupByItem.API_KEY_ID:
            return api_key_id()
        if self is UsageCompletionsRequestGroupByItem.MODEL:
            return model()
        if self is UsageCompletionsRequestGroupByItem.BATCH:
            return batch()
