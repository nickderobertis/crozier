

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RequirementType(enum.StrEnum):
    """
    Requirement fulfillment type
    """

    DATA = "DATA"
    APPROVAL = "APPROVAL"
    AUTOMATED = "AUTOMATED"
    FULFILLMENT = "FULFILLMENT"
    EXTERNAL = "EXTERNAL"

    def visit(
        self,
        data: typing.Callable[[], T_Result],
        approval: typing.Callable[[], T_Result],
        automated: typing.Callable[[], T_Result],
        fulfillment: typing.Callable[[], T_Result],
        external: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RequirementType.DATA:
            return data()
        if self is RequirementType.APPROVAL:
            return approval()
        if self is RequirementType.AUTOMATED:
            return automated()
        if self is RequirementType.FULFILLMENT:
            return fulfillment()
        if self is RequirementType.EXTERNAL:
            return external()
