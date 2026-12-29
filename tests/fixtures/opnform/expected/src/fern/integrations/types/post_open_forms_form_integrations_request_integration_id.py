

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostOpenFormsFormIntegrationsRequestIntegrationId(enum.StrEnum):
    """
    Use "webhook" for a generic webhook or "make" for the official OpnForm app on Make
    """

    WEBHOOK = "webhook"
    MAKE = "make"

    def visit(self, webhook: typing.Callable[[], T_Result], make: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostOpenFormsFormIntegrationsRequestIntegrationId.WEBHOOK:
            return webhook()
        if self is PostOpenFormsFormIntegrationsRequestIntegrationId.MAKE:
            return make()
