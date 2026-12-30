

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostOpenFormsFormIntegrationsRequestStatus(enum.StrEnum):
    """
    The initial status of the webhook
    """

    ACTIVE = "active"
    INACTIVE = "inactive"

    def visit(self, active: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostOpenFormsFormIntegrationsRequestStatus.ACTIVE:
            return active()
        if self is PostOpenFormsFormIntegrationsRequestStatus.INACTIVE:
            return inactive()
