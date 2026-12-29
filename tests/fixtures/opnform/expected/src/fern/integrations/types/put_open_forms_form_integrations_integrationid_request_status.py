

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutOpenFormsFormIntegrationsIntegrationidRequestStatus(enum.StrEnum):
    """
    The status of the webhook
    """

    ACTIVE = "active"
    INACTIVE = "inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutOpenFormsFormIntegrationsIntegrationidRequestStatus.ACTIVE:
            return active()
        if self is PutOpenFormsFormIntegrationsIntegrationidRequestStatus.INACTIVE:
            return inactive()
