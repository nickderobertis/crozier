

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkflowResponseWorkflowStatus(enum.StrEnum):
    """
    This attribute declares whether this workflow task is approved or rejected.
    """

    CREATED = "CREATED"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    REGISTERED = "REGISTERED"

    def visit(
        self,
        created: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        registered: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkflowResponseWorkflowStatus.CREATED:
            return created()
        if self is WorkflowResponseWorkflowStatus.APPROVED:
            return approved()
        if self is WorkflowResponseWorkflowStatus.REJECTED:
            return rejected()
        if self is WorkflowResponseWorkflowStatus.REGISTERED:
            return registered()
