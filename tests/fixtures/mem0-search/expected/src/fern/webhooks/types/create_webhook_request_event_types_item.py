

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateWebhookRequestEventTypesItem(enum.StrEnum):
    MEMORY_ADD = "memory:add"
    MEMORY_UPDATE = "memory:update"
    MEMORY_DELETE = "memory:delete"

    def visit(
        self,
        memory_add: typing.Callable[[], T_Result],
        memory_update: typing.Callable[[], T_Result],
        memory_delete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateWebhookRequestEventTypesItem.MEMORY_ADD:
            return memory_add()
        if self is CreateWebhookRequestEventTypesItem.MEMORY_UPDATE:
            return memory_update()
        if self is CreateWebhookRequestEventTypesItem.MEMORY_DELETE:
            return memory_delete()
