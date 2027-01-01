

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StorageListErrorCode(enum.StrEnum):
    MISSING_API_KEY = "MISSING_API_KEY"
    INVALID_API_KEY = "INVALID_API_KEY"
    INSUFFICIENT_PERMISSIONS = "INSUFFICIENT_PERMISSIONS"
    STORAGE_RESERVED_PATH = "STORAGE_RESERVED_PATH"
    INVALID_QUERY_PARAMS = "INVALID_QUERY_PARAMS"
    INVALID_PATH = "INVALID_PATH"
    STORAGE_LIST_ERROR = "STORAGE_LIST_ERROR"
    UNEXPECTED_ERROR = "UNEXPECTED_ERROR"

    def visit(
        self,
        missing_api_key: typing.Callable[[], T_Result],
        invalid_api_key: typing.Callable[[], T_Result],
        insufficient_permissions: typing.Callable[[], T_Result],
        storage_reserved_path: typing.Callable[[], T_Result],
        invalid_query_params: typing.Callable[[], T_Result],
        invalid_path: typing.Callable[[], T_Result],
        storage_list_error: typing.Callable[[], T_Result],
        unexpected_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StorageListErrorCode.MISSING_API_KEY:
            return missing_api_key()
        if self is StorageListErrorCode.INVALID_API_KEY:
            return invalid_api_key()
        if self is StorageListErrorCode.INSUFFICIENT_PERMISSIONS:
            return insufficient_permissions()
        if self is StorageListErrorCode.STORAGE_RESERVED_PATH:
            return storage_reserved_path()
        if self is StorageListErrorCode.INVALID_QUERY_PARAMS:
            return invalid_query_params()
        if self is StorageListErrorCode.INVALID_PATH:
            return invalid_path()
        if self is StorageListErrorCode.STORAGE_LIST_ERROR:
            return storage_list_error()
        if self is StorageListErrorCode.UNEXPECTED_ERROR:
            return unexpected_error()
