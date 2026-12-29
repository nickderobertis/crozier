

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApiKeyPermission(enum.StrEnum):
    """
    API key permissions.
    """

    READ = "read"
    WRITE = "write"
    DELETE = "delete"
    ADMIN = "admin"
    CRAWL_JOBS_CREATE = "crawl_jobs:create"
    CRAWL_JOBS_READ = "crawl_jobs:read"
    CRAWL_JOBS_CANCEL = "crawl_jobs:cancel"
    DATASETS_READ = "datasets:read"
    DATASETS_EXPORT = "datasets:export"

    def visit(
        self,
        read: typing.Callable[[], T_Result],
        write: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
        admin: typing.Callable[[], T_Result],
        crawl_jobs_create: typing.Callable[[], T_Result],
        crawl_jobs_read: typing.Callable[[], T_Result],
        crawl_jobs_cancel: typing.Callable[[], T_Result],
        datasets_read: typing.Callable[[], T_Result],
        datasets_export: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ApiKeyPermission.READ:
            return read()
        if self is ApiKeyPermission.WRITE:
            return write()
        if self is ApiKeyPermission.DELETE:
            return delete()
        if self is ApiKeyPermission.ADMIN:
            return admin()
        if self is ApiKeyPermission.CRAWL_JOBS_CREATE:
            return crawl_jobs_create()
        if self is ApiKeyPermission.CRAWL_JOBS_READ:
            return crawl_jobs_read()
        if self is ApiKeyPermission.CRAWL_JOBS_CANCEL:
            return crawl_jobs_cancel()
        if self is ApiKeyPermission.DATASETS_READ:
            return datasets_read()
        if self is ApiKeyPermission.DATASETS_EXPORT:
            return datasets_export()
