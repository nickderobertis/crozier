

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UsageEmbeddingsRequestGroupByItem(enum.StrEnum):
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
        if self is UsageEmbeddingsRequestGroupByItem.PROJECT_ID:
            return project_id()
        if self is UsageEmbeddingsRequestGroupByItem.USER_ID:
            return user_id()
        if self is UsageEmbeddingsRequestGroupByItem.API_KEY_ID:
            return api_key_id()
        if self is UsageEmbeddingsRequestGroupByItem.MODEL:
            return model()
