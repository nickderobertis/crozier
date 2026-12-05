

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UsageImagesRequestGroupByItem(enum.StrEnum):
    PROJECT_ID = "project_id"
    USER_ID = "user_id"
    API_KEY_ID = "api_key_id"
    MODEL = "model"
    SIZE = "size"
    SOURCE = "source"

    def visit(
        self,
        project_id: typing.Callable[[], T_Result],
        user_id: typing.Callable[[], T_Result],
        api_key_id: typing.Callable[[], T_Result],
        model: typing.Callable[[], T_Result],
        size: typing.Callable[[], T_Result],
        source: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UsageImagesRequestGroupByItem.PROJECT_ID:
            return project_id()
        if self is UsageImagesRequestGroupByItem.USER_ID:
            return user_id()
        if self is UsageImagesRequestGroupByItem.API_KEY_ID:
            return api_key_id()
        if self is UsageImagesRequestGroupByItem.MODEL:
            return model()
        if self is UsageImagesRequestGroupByItem.SIZE:
            return size()
        if self is UsageImagesRequestGroupByItem.SOURCE:
            return source()
