

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1RuleTriggerType(enum.StrEnum):
    """
    Identifies the trigger type for running the policy.
    """

    UNKNOWN = "UNKNOWN"
    ON_CREATE = "ON_CREATE"
    ON_UPDATE = "ON_UPDATE"
    ON_CREATE_LINK = "ON_CREATE_LINK"
    ON_DELETE_LINK = "ON_DELETE_LINK"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        on_create: typing.Callable[[], T_Result],
        on_update: typing.Callable[[], T_Result],
        on_create_link: typing.Callable[[], T_Result],
        on_delete_link: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1RuleTriggerType.UNKNOWN:
            return unknown()
        if self is GoogleCloudContentwarehouseV1RuleTriggerType.ON_CREATE:
            return on_create()
        if self is GoogleCloudContentwarehouseV1RuleTriggerType.ON_UPDATE:
            return on_update()
        if self is GoogleCloudContentwarehouseV1RuleTriggerType.ON_CREATE_LINK:
            return on_create_link()
        if self is GoogleCloudContentwarehouseV1RuleTriggerType.ON_DELETE_LINK:
            return on_delete_link()
