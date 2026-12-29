

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebhookVerb(enum.StrEnum):
    """
    The HTTP verb to be used when invoking the target URL.
    """

    GET = "GET"
    PUT = "PUT"
    POST = "POST"

    def visit(
        self,
        get: typing.Callable[[], T_Result],
        put: typing.Callable[[], T_Result],
        post: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebhookVerb.GET:
            return get()
        if self is WebhookVerb.PUT:
            return put()
        if self is WebhookVerb.POST:
            return post()
