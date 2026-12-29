

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddActionWebhookRequestConfigOptsMethod(enum.StrEnum):
    POST = "POST"
    GET = "GET"
    DELETE = "DELETE"

    def visit(
        self,
        post: typing.Callable[[], T_Result],
        get: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AddActionWebhookRequestConfigOptsMethod.POST:
            return post()
        if self is AddActionWebhookRequestConfigOptsMethod.GET:
            return get()
        if self is AddActionWebhookRequestConfigOptsMethod.DELETE:
            return delete()
