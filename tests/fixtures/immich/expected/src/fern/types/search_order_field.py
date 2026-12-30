

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SearchOrderField(enum.StrEnum):
    FILE_CREATED_AT = "fileCreatedAt"
    LOCAL_DATE_TIME = "localDateTime"
    FILE_SIZE_IN_BYTES = "fileSizeInBytes"
    RATING = "rating"

    def visit(
        self,
        file_created_at: typing.Callable[[], T_Result],
        local_date_time: typing.Callable[[], T_Result],
        file_size_in_bytes: typing.Callable[[], T_Result],
        rating: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SearchOrderField.FILE_CREATED_AT:
            return file_created_at()
        if self is SearchOrderField.LOCAL_DATE_TIME:
            return local_date_time()
        if self is SearchOrderField.FILE_SIZE_IN_BYTES:
            return file_size_in_bytes()
        if self is SearchOrderField.RATING:
            return rating()
