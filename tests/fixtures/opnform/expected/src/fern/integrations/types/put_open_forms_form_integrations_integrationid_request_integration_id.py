

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId(enum.StrEnum):
    """
    Must be "webhook"
    """

    WEBHOOK = "webhook"

    def visit(self, webhook: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutOpenFormsFormIntegrationsIntegrationidRequestIntegrationId.WEBHOOK:
            return webhook()
