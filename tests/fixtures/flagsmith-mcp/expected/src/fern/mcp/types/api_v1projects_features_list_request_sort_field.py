

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ApiV1ProjectsFeaturesListRequestSortField(enum.StrEnum):
    CREATED_DATE = "created_date"
    NAME = "name"

    def visit(self, created_date: typing.Callable[[], T_Result], name: typing.Callable[[], T_Result]) -> T_Result:
        if self is ApiV1ProjectsFeaturesListRequestSortField.CREATED_DATE:
            return created_date()
        if self is ApiV1ProjectsFeaturesListRequestSortField.NAME:
            return name()
