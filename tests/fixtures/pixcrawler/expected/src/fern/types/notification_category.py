

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NotificationCategory(enum.StrEnum):
    """
    Notification categories.
    """

    CRAWL_JOB = "crawl_job"
    PAYMENT = "payment"
    SYSTEM = "system"
    SECURITY = "security"
    DATASET = "dataset"
    PROJECT = "project"

    def visit(
        self,
        crawl_job: typing.Callable[[], T_Result],
        payment: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
        security: typing.Callable[[], T_Result],
        dataset: typing.Callable[[], T_Result],
        project: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NotificationCategory.CRAWL_JOB:
            return crawl_job()
        if self is NotificationCategory.PAYMENT:
            return payment()
        if self is NotificationCategory.SYSTEM:
            return system()
        if self is NotificationCategory.SECURITY:
            return security()
        if self is NotificationCategory.DATASET:
            return dataset()
        if self is NotificationCategory.PROJECT:
            return project()
